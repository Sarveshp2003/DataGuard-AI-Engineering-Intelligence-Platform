select
    p.id as payment_id,
    p.order_id,
    p.payment_method,
    p.payment_status,
    p.amount as payment_amount,
    p.transaction_date,
    o.customer_id,
    o.total_amount as order_total,
    (p.amount - o.total_amount) as payment_difference
from {{ ref('payments') }} p
left join {{ ref('orders') }} o
    on p.order_id = o.id
