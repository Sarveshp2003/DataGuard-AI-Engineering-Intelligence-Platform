package com.dataguard.dto;

import java.time.LocalDateTime;

public record CustomerResponse(
        Long id,
        String firstName,
        String lastName,
        String email,
        String phone,
        String city,
        String state,
        String country,
        LocalDateTime createdAt,
        LocalDateTime updatedAt
) {}