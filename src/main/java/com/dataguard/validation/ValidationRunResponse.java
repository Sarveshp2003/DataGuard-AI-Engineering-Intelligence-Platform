package com.dataguard.validation;

import java.time.LocalDateTime;

public record ValidationRunResponse(
        String runId,
        String status,
        String message,
        String reportPath,
        LocalDateTime createdAt
) {
}
