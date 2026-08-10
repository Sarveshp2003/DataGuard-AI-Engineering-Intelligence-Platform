select
    id,
    email
from {{ ref('customers') }}
where email !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$'
