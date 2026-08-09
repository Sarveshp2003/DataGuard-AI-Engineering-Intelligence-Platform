package com.dataguard.service;

import com.dataguard.dto.OrderRequest;
import com.dataguard.dto.OrderResponse;
import com.dataguard.entity.Customer;
import com.dataguard.entity.Order;
import com.dataguard.exceptions.ResourceNotFoundException;
import com.dataguard.repository.CustomerRepository;
import com.dataguard.repository.OrderRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@Transactional
public class OrderService {

    private final OrderRepository orderRepository;
    private final CustomerRepository customerRepository;

    public OrderService(
            OrderRepository orderRepository,
            CustomerRepository customerRepository) {

        this.orderRepository = orderRepository;
        this.customerRepository = customerRepository;
    }

    public OrderResponse create(OrderRequest request) {

        Customer customer = findCustomer(request.customerId());

        Order order = new Order();

        order.setCustomer(customer);
        order.setOrderDate(request.orderDate());
        order.setStatus(request.status());
        order.setTotalAmount(request.totalAmount());

        return toResponse(orderRepository.save(order));
    }

    @Transactional(readOnly = true)
    public List<OrderResponse> findAll() {

        return orderRepository.findAll()
                .stream()
                .map(this::toResponse)
                .toList();
    }

    @Transactional(readOnly = true)
    public OrderResponse findById(Long id) {

        return orderRepository.findById(id)
                .map(this::toResponse)
                .orElseThrow(() ->
                        new ResourceNotFoundException(
                                "Order not found: " + id
                        )
                );
    }

    public OrderResponse update(Long id, OrderRequest request) {

        Order order = orderRepository.findById(id)
                .orElseThrow(() ->
                        new ResourceNotFoundException(
                                "Order not found: " + id
                        )
                );

        Customer customer = findCustomer(request.customerId());

        order.setCustomer(customer);
        order.setOrderDate(request.orderDate());
        order.setStatus(request.status());
        order.setTotalAmount(request.totalAmount());

        return toResponse(orderRepository.save(order));
    }

    public void delete(Long id) {

        if (!orderRepository.existsById(id)) {
            throw new ResourceNotFoundException(
                    "Order not found: " + id
            );
        }

        orderRepository.deleteById(id);
    }

    private Customer findCustomer(Long id) {

        return customerRepository.findById(id)
                .orElseThrow(() ->
                        new ResourceNotFoundException(
                                "Customer not found: " + id
                        )
                );
    }

    private OrderResponse toResponse(Order order) {

        return new OrderResponse(
                order.getId(),
                order.getCustomer().getId(),
                order.getOrderDate(),
                order.getStatus(),
                order.getTotalAmount(),
                order.getCreatedAt(),
                order.getUpdatedAt()
        );
    }
}