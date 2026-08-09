package com.dataguard.migration;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/migrations")
public class MigrationController {


    private final MigrationService migrationService;

    public MigrationController(
            MigrationService migrationService
    ) {
        this.migrationService = migrationService;
    }

    @PostMapping("/run")
    public ResponseEntity<MigrationResponse> runMigration() {

        MigrationResponse response =
                migrationService.runMigration();

        if ("PASSED".equals(response.status())) {
            return ResponseEntity.ok(response);
        }

        return ResponseEntity.internalServerError()
                .body(response);
    }


}
