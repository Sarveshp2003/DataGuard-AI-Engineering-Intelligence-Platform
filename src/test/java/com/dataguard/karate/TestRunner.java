package com.dataguard.karate;

import com.intuit.karate.junit5.Karate;

class TestRunner {

    @Karate.Test
    Karate testCustomerApi() {
        return Karate.run("features/customers")
                .relativeTo(getClass());
    }
}
