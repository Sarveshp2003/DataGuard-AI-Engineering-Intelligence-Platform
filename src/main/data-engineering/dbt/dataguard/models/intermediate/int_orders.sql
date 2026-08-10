select
    o.id as order_id,
    o.customer_id,
    o.order_date,
    o.status,
    o.total_amount,
    c.first_name,
    c.last_name,
    c.email
from {{ ref('orders') }} o
left join {{ ref('customers') }} c
    on o.customer_id = c.id
