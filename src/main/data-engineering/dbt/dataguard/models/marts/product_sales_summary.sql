{{ config(materialized="table") }}

select
    p.id as product_id,
    p.product_name,
    p.category,
    p.price as current_price,
    p.stock_quantity,
    count(distinct oi.order_id) as total_orders,
    sum(oi.quantity) as units_sold,
    sum(oi.total_price) as total_sales,
    avg(oi.unit_price) as average_selling_price,
    min(o.order_date) as first_sale_date,
    max(o.order_date) as last_sale_date
from {{ ref('products') }} p
left join {{ ref('order_items') }} oi
    on p.id = oi.product_id
left join {{ ref('orders') }} o
    on oi.order_id = o.id
group by
    p.id,
    p.product_name,
    p.category,
    p.price,
    p.stock_quantity
