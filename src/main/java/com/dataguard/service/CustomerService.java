package com.dataguard.service;

import com.dataguard.dto.CustomerRequest;
import com.dataguard.dto.CustomerResponse;
import com.dataguard.entity.Customer;
import com.dataguard.exceptions.ResourceAlreadyExistsException;
import com.dataguard.exceptions.ResourceNotFoundException;
import com.dataguard.repository.CustomerRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@Transactional
public class CustomerService {

    private final CustomerRepository repository;

    public CustomerService(CustomerRepository repository) {
        this.repository = repository;
    }

    public CustomerResponse create(CustomerRequest request) {

        if (repository.existsByEmail(request.email())) {
            throw new ResourceAlreadyExistsException(
                    "Customer with email already exists: " + request.email()
            );
        }

        Customer customer = new Customer();

        customer.setFirstName(request.firstName());
        customer.setLastName(request.lastName());
        customer.setEmail(request.email());
        customer.setPhone(request.phone());
        customer.setCity(request.city());
        customer.setState(request.state());
        customer.setCountry(request.country());

        return toResponse(repository.save(customer));
    }

    @Transactional(readOnly = true)
    public List<CustomerResponse> findAll() {
        return repository.findAll()
                .stream()
                .map(this::toResponse)
                .toList();
    }

    @Transactional(readOnly = true)
    public CustomerResponse findById(Long id) {

        Customer customer = repository.findById(id)
                .orElseThrow(() ->
                        new ResourceNotFoundException(
                                "Customer not found: " + id
                        )
                );

        return toResponse(customer);
    }

    public CustomerResponse update(Long id, CustomerRequest request) {

        Customer customer = repository.findById(id)
                .orElseThrow(() ->
                        new ResourceNotFoundException(
                                "Customer not found: " + id
                        )
                );

        if (!customer.getEmail().equals(request.email())
                && repository.existsByEmail(request.email())) {

            throw new ResourceAlreadyExistsException(
                    "Customer with email already exists: " + request.email()
            );
        }

        customer.setFirstName(request.firstName());
        customer.setLastName(request.lastName());
        customer.setEmail(request.email());
        customer.setPhone(request.phone());
        customer.setCity(request.city());
        customer.setState(request.state());
        customer.setCountry(request.country());

        return toResponse(repository.save(customer));
    }

    public void delete(Long id) {

        if (!repository.existsById(id)) {
            throw new ResourceNotFoundException(
                    "Customer not found: " + id
            );
        }

        repository.deleteById(id);
    }

    private CustomerResponse toResponse(Customer customer) {

        return new CustomerResponse(
                customer.getId(),
                customer.getFirstName(),
                customer.getLastName(),
                customer.getEmail(),
                customer.getPhone(),
                customer.getCity(),
                customer.getState(),
                customer.getCountry(),
                customer.getCreatedAt(),
                customer.getUpdatedAt()
        );
    }
}