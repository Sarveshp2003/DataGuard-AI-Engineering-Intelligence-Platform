{{ config(materialized="table") }}

select
    o.order_id,
    o.customer_id,
    o.first_name,
    o.last_name,
    o.order_date,
    o.status as order_status,
    o.total_amount as order_amount,
    p.payment_id,
    p.payment_method,
    p.payment_status,
    p.payment_amount,
    p.transaction_date,
    case
        when p.payment_status = 'SUCCESS'
             and p.payment_amount = o.total_amount
        then 'MATCHED'
        when p.payment_status = 'SUCCESS'
             and p.payment_amount <> o.total_amount
        then 'AMOUNT_MISMATCH'
        when p.payment_status <> 'SUCCESS'
        then 'PAYMENT_NOT_SUCCESSFUL'
        else 'NO_PAYMENT'
    end as payment_reconciliation_status
from {{ ref('int_orders') }} o
left join {{ ref('int_payments') }} p
    on o.order_id = p.order_id
