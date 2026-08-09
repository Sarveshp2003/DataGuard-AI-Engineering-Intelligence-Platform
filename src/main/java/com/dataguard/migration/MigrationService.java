package com.dataguard.migration;

import com.dataguard.migration.MigrationResponse;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.io.BufferedReader;
import java.io.File;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.stream.Collectors;

@Service
public class MigrationService {

    @Value("${dataguard.migration.python-executable}")
    private String pythonExecutable;

    @Value("${dataguard.migration.working-directory}")
    private String workingDirectory;

    @Value("${dataguard.migration.module}")
    private String migrationModule;

    @Value("${dataguard.migration.report-path}")
    private String reportPath;

    public MigrationResponse runMigration() {

        try {
            ProcessBuilder processBuilder = new ProcessBuilder(
                    pythonExecutable,
                    "-m",
                    migrationModule
            );

            processBuilder.directory(
                    new File(workingDirectory)
            );

            processBuilder.redirectErrorStream(true);

            Process process = processBuilder.start();

            String output;

            try (BufferedReader reader =
                         new BufferedReader(
                                 new InputStreamReader(
                                         process.getInputStream(),
                                         StandardCharsets.UTF_8
                                 )
                         )) {

                output = reader.lines()
                        .collect(Collectors.joining(
                                System.lineSeparator()
                        ));
            }

            int exitCode = process.waitFor();

            if (exitCode != 0) {
                return new MigrationResponse(
                        "FAILED",
                        output,
                        null
                );
            }

            return new MigrationResponse(
                    "PASSED",
                    output,
                    reportPath
            );

        } catch (Exception exception) {

            return new MigrationResponse(
                    "FAILED",
                    exception.getMessage(),
                    null
            );
        }
    }
}

