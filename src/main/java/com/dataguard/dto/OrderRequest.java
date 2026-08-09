package com.dataguard.dto;

import com.dataguard.entity.OrderStatus;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;

import java.math.BigDecimal;
import java.time.LocalDateTime;

public record OrderRequest(

        @NotNull
        Long customerId,

        LocalDateTime orderDate,

        @NotNull
        OrderStatus status,

        @NotNull
        @DecimalMin("0.00")
        BigDecimal totalAmount
) {}