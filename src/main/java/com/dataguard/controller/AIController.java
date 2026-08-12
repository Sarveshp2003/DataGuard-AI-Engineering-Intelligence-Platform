package com.dataguard.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.Map;
import java.util.HashMap;
import java.util.List;

@RestController
@RequestMapping("/api/v1/ai")
@Tag(name = "AI", description = "AI-assisted engineering APIs")
public class AIController {

    /**
     * Query database using natural language
     * This endpoint integrates RAG + NL SQL generation
     */
    @PostMapping("/query-assistant")
    @Operation(summary = "Query data using natural language (RAG + NL SQL)")
    public Map<String, Object> queryAssistant(@RequestBody Map<String, String> request) {
        String question = request.getOrDefault("question", "");
        
        Map<String, Object> response = new HashMap<>();
        response.put("question", question);
        
        try {
            // Call Python NL SQL generator service
            String result = callPythonNLSQL(question);
            response.put("result", result);
            response.put("status", "success");
        } catch (Exception e) {
            response.put("error", e.getMessage());
            response.put("status", "error");
            response.put("suggestion", "Make sure the Python NL SQL service is running on port 9999");
        }
        
        return response;
    }

    /**
     * Call Python NL SQL service (fallback to mock if not available)
     */
    private String callPythonNLSQL(String question) throws Exception {
        try {
            // Try to connect to Python service
            String pythonServiceUrl = "http://localhost:9999/query";
            java.net.HttpURLConnection conn = (java.net.HttpURLConnection) 
                new java.net.URL(pythonServiceUrl).openConnection();
            conn.setRequestMethod("POST");
            conn.setRequestProperty("Content-Type", "application/json");
            conn.setDoOutput(true);
            
            // Send request
            String jsonRequest = "{\"question\":\"" + question.replace("\"", "\\\"") + "\"}";
            conn.getOutputStream().write(jsonRequest.getBytes());
            
            // Read response
            BufferedReader reader = new BufferedReader(
                new InputStreamReader(conn.getInputStream())
            );
            StringBuilder response = new StringBuilder();
            String line;
            while ((line = reader.readLine()) != null) {
                response.append(line);
            }
            reader.close();
            
            return response.toString();
        } catch (Exception e) {
            // Fallback to mock response
            return generateMockNLSQLResponse(question);
        }
    }

    /**
     * Generate mock response for demo purposes
     */
    private String generateMockNLSQLResponse(String question) {
        Map<String, Object> mockResponse = new HashMap<>();
        
        if (question.toLowerCase().contains("customer")) {
            mockResponse.put("question", question);
            mockResponse.put("generated_sql", "SELECT * FROM customers LIMIT 10");
            mockResponse.put("status", "success");
            mockResponse.put("note", "Mock response - Python service not running");
        } else if (question.toLowerCase().contains("product")) {
            mockResponse.put("question", question);
            mockResponse.put("generated_sql", "SELECT * FROM products LIMIT 10");
            mockResponse.put("status", "success");
            mockResponse.put("note", "Mock response - Python service not running");
        } else if (question.toLowerCase().contains("order")) {
            mockResponse.put("question", question);
            mockResponse.put("generated_sql", "SELECT * FROM orders LIMIT 10");
            mockResponse.put("status", "success");
            mockResponse.put("note", "Mock response - Python service not running");
        } else {
            mockResponse.put("question", question);
            mockResponse.put("generated_sql", "SELECT 1 as result");
            mockResponse.put("status", "success");
            mockResponse.put("note", "Mock response - Python service not running");
        }
        
        return mockResponse.toString();
    }

    @PostMapping("/explain-failure")
    @Operation(summary = "Explain a pipeline failure")
    public Map<String, Object> explainFailure(@RequestBody Map<String, Object> request) {
        return Map.of(
                "summary", "The reported failure appears to be related to NULL values in customer records",
                "recommendation", "Validate incoming records before loading them into the warehouse"
        );
    }

    @PostMapping("/generate-tests")
    @Operation(summary = "Generate API test suggestions")
    public Map<String, Object> generateTests(@RequestBody Map<String, Object> request) {
        return Map.of(
                "tests", List.of(
                        "Create customer with valid data",
                        "Reject missing email",
                        "Reject duplicate email"
                )
        );
    }

    @PostMapping("/query-data")
    @Operation(summary = "Query data using natural language (legacy endpoint)")
    public Map<String, Object> queryData(@RequestBody Map<String, Object> request) {
        return Map.of(
                "sql", "SELECT * FROM customers LIMIT 10",
                "message", "Use /api/v1/ai/query-assistant instead for RAG-powered queries"
        );
    }
}

