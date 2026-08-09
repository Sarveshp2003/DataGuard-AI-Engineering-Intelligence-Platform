package com.dataguard.service;

import com.dataguard.dto.CustomerRequest;
import com.dataguard.dto.CustomerResponse;
import com.dataguard.entity.Customer;
import com.dataguard.repository.CustomerRepository;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class CustomerServiceTest {

    @Mock
    private CustomerRepository repository;

    @InjectMocks
    private CustomerService service;

    @Test
    void shouldCreateCustomer() {

        CustomerRequest request = new CustomerRequest(
                "John",
                "Doe",
                "john.doe@example.com",
                "9876543210",
                "Nagpur",
                "Maharashtra",
                "India"
        );

        Customer customer = new Customer();

        customer.setFirstName("John");
        customer.setLastName("Doe");
        customer.setEmail("john.doe@example.com");
        customer.setPhone("9876543210");
        customer.setCity("Nagpur");
        customer.setState("Maharashtra");
        customer.setCountry("India");

        when(repository.existsByEmail(request.email()))
                .thenReturn(false);

        when(repository.save(any(Customer.class)))
                .thenReturn(customer);

        CustomerResponse response = service.create(request);

        assertEquals("John", response.firstName());
        assertEquals("Doe", response.lastName());
        assertEquals("john.doe@example.com", response.email());

        verify(repository).save(any(Customer.class));
    }
}