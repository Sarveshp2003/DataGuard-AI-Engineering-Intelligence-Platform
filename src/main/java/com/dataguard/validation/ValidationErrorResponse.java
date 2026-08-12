package com.dataguard.validation;

public record ValidationErrorResponse(
        String code,
        String message,
        String entity
) {
}
