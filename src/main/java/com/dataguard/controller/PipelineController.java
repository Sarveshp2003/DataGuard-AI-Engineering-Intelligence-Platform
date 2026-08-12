package com.dataguard.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.web.bind.annotation.*;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/v1/pipelines")
@Tag(name = "Pipelines", description = "Pipeline execution APIs")
public class PipelineController {

    @PostMapping("/{pipelineId}/run")
    @Operation(summary = "Run a pipeline")
    public Map<String, Object> runPipeline(@PathVariable String pipelineId) {
        return Map.of(
                "pipelineId", pipelineId,
                "status", "QUEUED",
                "message", "Pipeline execution has been accepted",
                "startedAt", LocalDateTime.now().toString()
        );
    }

    @GetMapping("/{pipelineId}/status")
    @Operation(summary = "Get pipeline status")
    public Map<String, Object> getPipelineStatus(@PathVariable String pipelineId) {
        return Map.of(
                "pipelineId", pipelineId,
                "status", "RUNNING",
                "message", "Pipeline is currently executing"
        );
    }

    @GetMapping("/{pipelineId}/history")
    @Operation(summary = "Get pipeline history")
    public Map<String, Object> getPipelineHistory(@PathVariable String pipelineId) {
        return Map.of(
                "pipelineId", pipelineId,
                "history", List.of(
                        "2026-08-08T10:00:00Z - SUCCESS",
                        "2026-08-09T10:00:00Z - FAILED"
                )
        );
    }
}
