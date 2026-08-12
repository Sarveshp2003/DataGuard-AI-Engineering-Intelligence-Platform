package com.dataguard.validation;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.io.BufferedReader;
import java.io.File;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.stream.Collectors;

@Service
public class ValidationService {

    private final ObjectMapper objectMapper = new ObjectMapper();
    private final Map<String, ValidationRunResponse> runs = new ConcurrentHashMap<>();
    private final Map<String, List<ValidationErrorResponse>> runErrors = new ConcurrentHashMap<>();

    @Value("${dataguard.migration.python-executable:python}")
    private String pythonExecutable;

    @Value("${dataguard.migration.working-directory:src/main/data-engineering}")
    private String workingDirectory;

    public ValidationRunResponse runValidation() {
        String runId = "validation-" + UUID.randomUUID().toString().substring(0, 8);

        try {
            List<Map<String, Object>> sampleRecords = List.of(
                    Map.of("id", 1, "first_name", "John", "email", "john@example.com", "price", 10.0, "stock_quantity", 5),
                    Map.of("id", 2, "first_name", "Jane", "email", "bad-email", "price", -1.0, "stock_quantity", -1),
                    Map.of("id", 2, "first_name", "Jane", "email", "jane@example.com", "price", 5.0, "stock_quantity", 3)
            );

            Path payloadPath = Files.createTempFile("validation-input-", ".json");
            Files.writeString(payloadPath, objectMapper.writeValueAsString(sampleRecords));

            ProcessBuilder processBuilder = new ProcessBuilder(
                    pythonExecutable,
                    "validation/run_quality_check.py",
                    payloadPath.toString()
            );
            processBuilder.directory(new File(workingDirectory));
            processBuilder.redirectErrorStream(true);
            Process process = processBuilder.start();

            String output;
            try (BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream(), StandardCharsets.UTF_8))) {
                output = reader.lines().collect(Collectors.joining(System.lineSeparator()));
            }

            int exitCode = process.waitFor();
            if (exitCode != 0) {
                throw new IllegalStateException(output);
            }

            Map<String, Object> report = objectMapper.readValue(output, new TypeReference<>() {
            });
            String status = String.valueOf(report.getOrDefault("status", "FAILED"));
            List<ValidationErrorResponse> errors = new ArrayList<>();
            Map<String, Object> checks = (Map<String, Object>) report.get("checks");
            if (checks != null) {
                Map<String, Object> businessRules = (Map<String, Object>) checks.get("business_rules");
                if (businessRules != null) {
                    List<Map<String, Object>> issues = (List<Map<String, Object>>) businessRules.get("issues");
                    for (Map<String, Object> issue : issues) {
                        errors.add(new ValidationErrorResponse(
                                String.valueOf(issue.get("issue")),
                                String.valueOf(issue.get("value")),
                                "customers"
                        ));
                    }
                }
            }

            ValidationRunResponse response = new ValidationRunResponse(
                    runId,
                    status,
                    "Validation executed through the Python quality engine",
                    "src/main/data-engineering/reports/migration_report.json",
                    LocalDateTime.now()
            );
            runs.put(runId, response);
            runErrors.put(runId, errors);
            return response;
        } catch (Exception exception) {
            ValidationRunResponse response = new ValidationRunResponse(
                    runId,
                    "FAILED",
                    exception.getMessage(),
                    null,
                    LocalDateTime.now()
            );
            runs.put(runId, response);
            runErrors.put(runId, List.of());
            return response;
        }
    }

    public ValidationRunResponse getValidationRun(String runId) {
        return runs.getOrDefault(
                runId,
                new ValidationRunResponse(
                        runId,
                        "NOT_FOUND",
                        "Validation run was not found",
                        null,
                        LocalDateTime.now()
                )
        );
    }

    public List<ValidationErrorResponse> getValidationErrors(String runId) {
        return runErrors.getOrDefault(runId, List.of());
    }
}
