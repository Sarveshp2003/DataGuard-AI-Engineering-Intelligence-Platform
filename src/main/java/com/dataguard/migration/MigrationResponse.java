package com.dataguard.migration;

public record MigrationResponse(
        String status,
        String message,
        String reportPath
) {
}
