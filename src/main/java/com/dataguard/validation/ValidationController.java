package com.dataguard.validation;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/validation")
@Tag(name = "Validation", description = "Validation workflow APIs")
public class ValidationController {

    private final ValidationService validationService;

    public ValidationController(ValidationService validationService) {
        this.validationService = validationService;
    }

    @PostMapping("/run")
    @Operation(summary = "Start a validation run")
    public ValidationRunResponse runValidation() {
        return validationService.runValidation();
    }

    @GetMapping("/{runId}")
    @Operation(summary = "Get validation run status")
    public ValidationRunResponse getValidationRun(@PathVariable String runId) {
        return validationService.getValidationRun(runId);
    }

    @GetMapping("/{runId}/errors")
    @Operation(summary = "Get validation errors for a run")
    public List<ValidationErrorResponse> getValidationErrors(@PathVariable String runId) {
        return validationService.getValidationErrors(runId);
    }
}
