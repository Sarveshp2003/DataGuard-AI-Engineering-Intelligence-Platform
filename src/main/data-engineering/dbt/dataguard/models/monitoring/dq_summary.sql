select
            current_timestamp as checked_at,

            (
                select count(*)
                from pg_catalog.pg_views
                where schemaname = 'analytics'
            )
                +
            (
                select count(*)
                from pg_catalog.pg_tables
                where schemaname = 'analytics'
            ) as analytics_objects,

            case
                when (
                         select count(*)
                         from pg_catalog.pg_tables
                         where schemaname = 'analytics'
                           and tablename in (
                                             'customer_order_summary',
                                             'order_payment_summary',
                                             'product_sales_summary'
                             )
                     ) = 3
                    then 'HEALTHY'
                else 'UNHEALTHY'
                end as mart_status