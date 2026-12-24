PS C:\Users\user\OneDrive - Al al-Bayt University\Desktop\Data_Engineering_Project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& "c:\Users\user\OneDrive - Al al-Bayt University\Desktop\Data_Engineering_Project\.venv\Scripts\Activate.ps1")
(.venv) PS C:\Users\user\OneDrive - Al al-Bayt University\Desktop\Data_Engineering_Project> -- 1. إجمالي الوظائف والشركات الفريدة في السوق
>> SELECT
>>     COUNT(DISTINCT f.job_key) AS total_jobs,
>>     COUNT(DISTINCT c.company_id) AS unique_companies
>> FROM fact_job_postings f
>> LEFT JOIN dim_company c
>>     ON f.company_id = c.company_id;
>> 
>> -- 2. أكثر 10 شركات نشراً للوظائف
>> SELECT
>>     c.company,
>>     COUNT(DISTINCT f.job_key) AS job_count
>> FROM fact_job_postings f
>> JOIN dim_company c
>>     ON f.company_id = c.company_id
>> GROUP BY c.company
>> ORDER BY job_count DESC
>> LIMIT 10;
>> 
>> -- 3. توزيع الوظائف حسب العمل عن بُعد (Remote vs Non-Remote)
>> SELECT
>>     l.is_remote,
>>     COUNT(DISTINCT f.job_key) AS job_count,
>>     ROUND(100.0 * COUNT(DISTINCT f.job_key) / SUM(COUNT(DISTINCT f.job_key)) OVER (), 2) AS pct_share
>> FROM fact_job_postings f
>> JOIN dim_location l
>>     ON f.location_id = l.location_id
>> GROUP BY l.is_remote
>> ORDER BY job_count DESC;
>> 
>> -- 4. أكثر المواقع الجغرافية طلباً للوظائف
>> SELECT
>>     l.location,
>>     COUNT(DISTINCT f.job_key) AS job_count
>> FROM fact_job_postings f
>> JOIN dim_location l
>>     ON f.location_id = l.location_id
>> GROUP BY l.location
>> ORDER BY job_count DESC
>> LIMIT 10;
>> 
>> -- 5. توزيع الوظائف حسب نوع الدوام ومستوى الخبرة
>> SELECT
>>     m.job_type,
>>     m.job_level,
>>     COUNT(DISTINCT f.job_key) AS job_count
>> FROM fact_job_postings f
>> JOIN dim_job_meta m
>>     ON f.job_meta_id = m.job_meta_id
>> GROUP BY m.job_type, m.job_level
>> ORDER BY job_count DESC;
>> 
>> -- 6. أكثر 15 مهارة مطلوبة عبر جدول الربط (Bridge Table)
>> SELECT
>>     b.skill,
>>     COUNT(DISTINCT b.job_key) AS jobs_requiring_skill
>> FROM bridge_job_skills b
>> GROUP BY b.skill
>> ORDER BY jobs_requiring_skill DESC
>> LIMIT 15;
>> 
>> -- 7. ملخص شامل لأكثر الشركات توظيفاً مع عدد المهارات المرتبطة بإعلاناتها
>> SELECT
>>     c.company,
>>     COUNT(DISTINCT f.job_key) AS unique_jobs,
>>     COUNT(b.skill) AS skill_mentions
>> FROM fact_job_postings f
>> JOIN dim_company c
>>     ON f.company_id = c.company_id
>> LEFT JOIN bridge_job_skills b
>>     ON f.job_key = b.job_key
>> GROUP BY c.company
>> ORDER BY unique_jobs DESC
>> LIMIT 10;
>> 
At line:1 char:7
+ -- 1. إجمالي الوظائف والشركات الفريدة في السوق
+       ~~~~~~
Unexpected token 'إجمالي' in expression or statement.
At line:5 char:1
+ FROM fact_job_postings f
+ ~~~~
The 'from' keyword is not supported in this version of the language.
At line:9 char:7
+ -- 2. أكثر 10 شركات نشراً للوظائف
+       ~~~~
Unexpected token 'أكثر' in expression or statement.
At line:11 char:14
+     c.company,
+              ~
Missing argument in parameter list.
At line:13 char:1
+ FROM fact_job_postings f
+ ~~~~
The 'from' keyword is not supported in this version of the language.
At line:20 char:7
+ -- 3. توزيع الوظائف حسب العمل عن بُعد (Remote vs Non-Remote)
+       ~~~~~
Unexpected token 'توزيع' in expression or statement.
At line:22 char:16
+     l.is_remote,
+                ~
Missing argument in parameter list.
At line:24 char:18
+     ROUND(100.0 * COUNT(DISTINCT f.job_key) / SUM(COUNT(DISTINCT f.jo ...
+                  ~
You must provide a value expression following the '*' operator.
At line:24 char:19
+     ROUND(100.0 * COUNT(DISTINCT f.job_key) / SUM(COUNT(DISTINCT f.jo ...
+                   ~~~~~
Unexpected token 'COUNT' in expression or statement.
At line:24 char:18
+     ROUND(100.0 * COUNT(DISTINCT f.job_key) / SUM(COUNT(DISTINCT f.jo ...
+                  ~
Missing closing ')' in expression.
Not all parse errors were reported.  Correct the reported errors and try again.
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
    + FullyQualifiedErrorId : UnexpectedToken
 
(.venv) PS C:\Users\user\OneDrive - Al al-Bayt University\Desktop\Data_Engineering_Project> 