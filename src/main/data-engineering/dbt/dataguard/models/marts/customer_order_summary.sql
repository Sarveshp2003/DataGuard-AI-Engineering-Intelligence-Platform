{{ config(materialized="table") }}

select
    o.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.city,
    c.state,
    c.country,
    count(o.order_id) as total_orders,
    sum(o.total_amount) as total_order_value,
    avg(o.total_amount) as average_order_value,
    min(o.order_date) as first_order_date,
    max(o.order_date) as last_order_date,
    count(*) filter (where o.status = 'DELIVERED') as delivered_orders,
    count(*) filter (where o.status = 'PENDING') as pending_orders,
    count(*) filter (where o.status = 'CONFIRMED') as confirmed_orders,
    count(*) filter (where o.status = 'SHIPPED') as shipped_orders
from {{ ref('int_orders') }} o
left join {{ ref('customers') }} c
    on o.customer_id = c.id
group by
    o.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.city,
    c.state,
    c.country
