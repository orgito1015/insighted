-- Example mart (to be wired when dbt is configured)
with s as (
  select school_id, avg(score) as avg_survey, sum(n) as n_obs
  from fact_surveys
  group by 1
)
select d.school_id, d.name, d.region, s.avg_survey, s.n_obs
from dim_school d
left join s on s.school_id = d.school_id;
