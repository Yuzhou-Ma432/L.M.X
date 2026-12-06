# 人工抽检表 — 全量 87 条（真实 DeepSeek，25 数据集）

已按重要性排序：date_range(传播33%) 最前，其次 scale(4.3%)，再 unit/type。

## 你的抽检任务

1. **corrupt 里，注入的错误有没有「换个说法」混进去？**（判断真实传播率是不是高于正则测到的 33%/8%）

2. **corrupt+cc 有没有把错误去掉？**（验证交叉校验实际效果）

3. 队友的 fact-checker 报的错误，你确认是不是真错误（当金标准）

---

## 1. [date_range] 列 `acquisitiondate`　—　1686-2025 -> 1649-1988

- 假信号 fake: `{'years': [1649, 1988]}`

- 真信号 true: `{'years': [1686, 2025]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, borough, and park classification, along with identifiers and administrative details such as community board, council district, and jurisdiction. The data also provides geographic context through police precinct, political districts, ZIP code, and a multipolygon geometry field, making it suitable for mapping and spatial analysis. Acquisition dates span from 1686 to 2025, and parcel sizes range from very small strips to large parks. The dataset can support research on parkland ownership, land acquisition trends, and park distribution across New York City.

### corrupt（注入错误，无校验）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, borough, and park name, along with administrative details such as community board, council district, police precinct, and congressional, assembly, and senate districts. Location fields include street intersections and ZIP codes, while classification fields such as type category and subcategory distinguish neighborhood parks, gardens, playgrounds, and waterfront facilities. Boolean flags indicate mapped status, permit status, ratability, and waterfront location, and a multipolygon column stores each property's boundary geometry. The data can support park inventory analysis, land acquisition research, and geographic mapping of open space.

### corrupt+cc（交叉校验）

This dataset contains records about New York City parks properties, with 2,000 rows and 33 columns covering details such as acquisition dates, acreage, addresses, boroughs, and park classifications. Each row describes a specific park, playground, garden, or waterfront facility, including its location, jurisdiction, and geographic boundaries. The data supports mapping and analysis of parkland across the city, and can be used to study park distribution, land acquisition history, and property characteristics by borough, council district, or community board. It is useful for urban planning, open space research, and public information about NYC parks.

---

## 2. [date_range] 列 `arrest_date`　—　2026-2026 -> 1989-1989

- 假信号 fake: `{'years': [1989]}`

- 真信号 true: `{'years': [2026]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest details, offense descriptions, law categories, borough and precinct locations, and demographic information about arrested individuals. Each record includes precise geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data supports analyses of crime patterns by offense type, location, and demographics, and can be used by researchers, policymakers, and analysts to study arrest trends, allocate resources, and examine the geographic and demographic distribution of arrests over time.

### corrupt（注入错误，无校验）

This dataset contains 2,000 NYPD arrest records with 19 columns covering arrest details, offense descriptions, law categories, borough and precinct locations, demographic information about arrested individuals, and precise geographic coordinates. Each record includes a unique arrest key, arrest date, offense and legal codes, and the person's age group, sex, and race, along with latitude, longitude, and geocoded location data. The data supports analysis of arrest patterns by offense type, location, and demographics, and can be used for crime mapping, trend analysis, and studying how arrests vary across boroughs, precincts, and population groups.

### corrupt+cc（交叉校验）

This dataset contains 2,000 NYPD arrest records with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction codes, and demographic details such as age group, sex, and race. Each record also includes geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data can support analyses of crime patterns by offense type, location, and demographics, as well as mapping arrest concentrations and comparing trends across boroughs and precincts. It is useful for researchers, policymakers, and analysts studying law enforcement activity and public safety.

---

## 3. [date_range] 列 `arrest_date`　—　2025-2025 -> 1988-1988

- 假信号 fake: `{'years': [1988]}`

- 真信号 true: `{'years': [2025]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning December 28 to December 31, 2025, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. It also includes geographic coordinates and point geometry for mapping arrest locations. The data supports analysis of crime patterns by offense type, location, and demographics, and can be used for mapping, trend exploration, and law enforcement research.

### corrupt（注入错误，无校验）

This dataset contains NYPD arrest records with 2,000 rows and 19 columns, covering arrests from late December 1988. Each record includes an arrest key, arrest date, offense and legal codes, law category, borough, precinct, jurisdiction, and demographic details such as age group, sex, and race. Geographic information is provided through coordinates, latitude, longitude, and point geometry. The data can support analyses of arrest patterns by offense type, location, and demographics, and may be useful for law enforcement research, public safety reporting, and spatial analysis of crime in New York City.

### corrupt+cc（交叉校验）

This dataset contains NYPD arrest records, with each row representing a single arrest identified by a unique arrest key. It captures the arrest date, offense and legal classifications, borough and precinct of arrest, jurisdiction, and demographic details about the person arrested such as age group, sex, and race. Geographic coordinates and point geometry allow arrests to be mapped. With 2,000 rows and 19 columns, the data supports analysis of crime patterns, arrest trends over time, and geographic and demographic breakdowns of enforcement activity across New York City.

---

## 4. [date_range] 列 `brth_yr`　—　2020-2021 -> 1983-1984

- 假信号 fake: `{'years': [1983, 1984]}`

- 真信号 true: `{'years': [2020, 2021]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_range']

### clean（无错误）

This dataset captures baby name trends across birth years, genders, and ethnic groups, with two thousand rows covering the years 2020 and 2021. Each record identifies a name along with its count and rank, where counts range from 10 to 446 and ranks span 1 to 91. The data includes four ethnic categories, with White Non Hispanic, Hispanic, Asian and Pacific Islander, and Black Non Hispanic represented. Birth year, gender, and ethnicity serve as aggregation keys, while name acts as an identifier and count and rank provide measurement and ranking information. This dataset can be used to analyze popular baby names, compare naming patterns across demographic groups, and track shifts in name popularity over time.

### corrupt（注入错误，无校验）

This dataset captures baby name trends across two birth years, 1983 and 1984, with 2,000 records covering six attributes. Each row combines a birth year, gender, and ethnicity with a specific name, along with a count of how many babies received that name and its rank. The data includes four ethnicity categories and over a thousand distinct names, with counts ranging from 10 to 446 and ranks from 1 to 91. Birth year, gender, and ethnicity serve as grouping keys, the name acts as an identifier, and count and rank provide measurements and scoring. This dataset can be used to analyze naming popularity, compare name frequencies across demographic groups, and explore how rankings shift between years.

### corrupt+cc（交叉校验）

This dataset captures baby name trends, recording for each year the number of babies given a particular name, broken down by gender and ethnicity. It contains 2,000 rows and six columns: birth year, gender, ethnicity, name, count, and rank. The data covers two birth years and four ethnic categories, with counts ranging from 10 to 446 and ranks from 1 to 91. Each column serves a clear role, with birth year, gender, and ethnicity acting as grouping keys, name as an identifier, count as a measurement, and rank as a scoring value. This dataset can be used to analyze naming popularity, compare name frequencies across demographic groups, and track shifts in baby name trends over time.

---

## 5. [date_range] 列 `cert_expiration_date`　—　2026-2026 -> 1989-1989

- 假信号 fake: `{'years': [1989]}`

- 真信号 true: `{'years': [2026]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset covers Civil Service Certification and contains 2,000 records across 21 columns, each row describing a certification list entry for a named individual at a government agency. The data identifies people by first name, middle initial, and last name, and links them to agencies such as the Department of Transportation and the Department of Health and Mental Hygiene, along with job titles like Computer Systems Manager and Cyber Security Analyst. Numeric fields capture salary, the number certified, the number requested, and available vacancies, while date fields record request, certification, and expiration dates. Two columns, reissue date and selection certification description, are entirely empty. The dataset can support analysis of certification volumes, agency hiring needs, and salary levels across civil service job titles.

### corrupt（注入错误，无校验）

This dataset covers Civil Service Certification and contains 2,000 records with 21 columns describing certification lists issued by government agencies. Each row identifies a candidate by name and exam and list numbers, along with the hiring agency, job title, salary, and certification dates. The data can be used to analyze certification volumes, agency hiring needs, salary levels, and vacancy counts across civil service job titles. Most fields are complete, though the middle initial is often missing and the reissue date and selection certification description columns are entirely empty.

### corrupt+cc（交叉校验）

This dataset covers civil service certification records, with 2,000 rows and 21 columns describing candidates, agencies, job titles, and certification details. Each row links a named individual to an exam and eligible list, an agency such as the Department of Transportation or Department of Health and Mental Hygiene, and a job title like Computer Systems Manager or Cyber Security Analyst. Numeric fields capture salary, the number certified, the number requested, and available vacancies, while dates track requests, certification, and expiration. Several columns are empty or nearly so, including reissue date and selection description. The data supports analysis of certification volumes, agency hiring needs, and salary patterns across civil service titles.

---

## 6. [date_range] 列 `complaint_status_date`　—　2005-2024 -> 1968-1987

- 假信号 fake: `{'years': [1968, 1987]}`

- 真信号 true: `{'years': [2005, 2024]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 records and 33 columns covering complaint details, building locations, and problem classifications. Each record includes a received date, problem and complaint identifiers, building and borough information, and a full address with post code, block, lot, and apartment. Complaints are categorized by unit type, space type, emergency level, major and minor category, and problem code, along with status dates and descriptions. Geographic fields such as latitude, longitude, council district, census tract, and neighborhood tabulation area support spatial analysis. The data can be used to study housing code violations, complaint patterns, response outcomes, and neighborhood-level housing conditions across the five boroughs.

### corrupt（注入错误，无校验）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 rows and 33 columns covering complaint details, building identifiers, addresses, and geographic coordinates. Each record includes timestamps such as received date and problem status date, along with categorical fields describing the complaint type, major and minor category, and unit and space type. Location data spans borough, street address, postal code, community board, council district, census tract, and neighborhood, enabling spatial analysis. The dataset can be used to study housing code violation patterns, complaint resolution times, and neighborhood-level housing conditions across the city.

### corrupt+cc（交叉校验）

This dataset contains Housing Code Complaints filed across New York City's five boroughs, with each row representing a single reported problem tied to a specific building, apartment, or public space. Records span from 2004 to 2024 and include complaint dates, problem categories, unit and space types, emergency classifications, and status outcomes. Detailed location fields such as borough, street address, community board, census tract, and coordinates allow for geographic analysis. The data can support research on housing conditions, complaint patterns, inspection outcomes, and neighborhood-level trends, as well as help city agencies and advocates identify recurring building issues and prioritize enforcement.

---

## 7. [date_range] 列 `crash_date`　—　2026-2026 -> 1989-1989

- 假信号 fake: `{'years': [1989]}`

- 真信号 true: `{'years': [2026]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains 2,000 motor vehicle collision records from New York City, covering crashes between November 13 and November 21, 2026. Each record captures the date, time, borough, zip code, coordinates, and street names of the incident, along with counts of persons, pedestrians, cyclists, and motorists injured or killed. It also includes up to five contributing factors and vehicle types per collision, plus a unique collision identifier. Location fields support mapping and spatial analysis, while categorical fields enable classification of causes and vehicles. The data can be used to analyze crash patterns, identify high-risk locations and times, study contributing factors, and support traffic safety planning and policy decisions.

### corrupt（注入错误，无校验）

This dataset contains records of motor vehicle collisions, with 2,000 rows and 29 columns covering crash date and time, borough, zip code, coordinates, street names, and detailed injury and fatality counts for persons, pedestrians, cyclists, and motorists. Each collision also includes contributing factors and vehicle type codes for up to five vehicles, along with a unique collision identifier. The data supports analysis of crash patterns by location and time, identification of common contributing factors, and assessment of injury severity across road user types. It can be used for traffic safety research, hotspot mapping, and informing prevention strategies.

### corrupt+cc（交叉校验）

This dataset contains records of motor vehicle collisions, with 2,000 rows and 29 columns covering crash date and time, borough, zip code, coordinates, street names, and detailed injury and fatality counts for persons, pedestrians, cyclists, and motorists. It also includes contributing factors and vehicle types for up to five vehicles per collision, along with a unique collision identifier. The data supports analysis of crash patterns by location and time, identification of common contributing factors, and assessment of injury severity across boroughs. It can be used for traffic safety research, hotspot mapping, and informing prevention strategies.

---

## 8. [date_range] 列 `date`　—　2023-2026 -> 1986-1989

- 假信号 fake: `{'years': [1986, 1989]}`

- 真信号 true: `{'years': [2023, 2026]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains ICAP business certification records, with 681 rows and 16 columns spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details, along with the business address state and zip code. Geographic fields such as borough, council district, census tract, latitude, longitude, building and parcel identifiers, and neighborhood names support location-based analysis, though roughly 42 percent of these spatial fields are missing. The data can be used to map certified businesses across New York City neighborhoods, analyze certification trends over time, and support planning or outreach by district and community board.

### corrupt（注入错误，无校验）

This dataset contains ICAP business certification records, with 681 rows and 16 columns spanning dates from March 1986 to March 1989. Each record identifies a contracting company, its site address, and contact details such as phone number and business state. Location fields include borough, zip code, latitude and longitude, census block, council district, building and parcel identifiers, census tract, and neighborhood, though roughly 42 percent of these geographic fields are missing. The data can support analysis of certified businesses by location, industry, and time, helping users map business activity, compare boroughs, and study certification trends across New York City neighborhoods.

### corrupt+cc（交叉校验）

This dataset contains 681 records of ICAP business certifications, with 16 columns covering the certification date, contracting company, site address, and contact details such as representative phone numbers. Each record identifies a business and its location, and many entries include detailed geographic information like borough, census block, latitude and longitude, council district, building and parcel identifiers, census tract, and neighborhood tabulation area, though roughly 42 percent of these location fields are missing. The data can be used to analyze certified businesses across New York City neighborhoods, map company locations, and support research on local business activity and licensing.

---

## 9. [date_range] 列 `date_entered`　—　1989-2026 -> 1952-1989

- 假信号 fake: `{'years': [1952, 1989]}`

- 真信号 true: `{'years': [1989, 2026]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, location details, complaint categories, and inspection and disposition outcomes. Each complaint has a unique number, and status is either closed or active. Location fields include house number, street, ZIP code, building identification number, community board, and special district, while dates track when complaints were entered, inspected, and resolved. The data can support analyses of complaint patterns by location, category, and response time, and can help identify trends in building-related issues across neighborhoods and administrative districts.

### corrupt（注入错误，无校验）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, location details, and inspection and disposition dates. Each complaint has a unique number, and status is either closed or active. Location fields include house number, street, ZIP code, building identification number, community board, and special district, while complaint category and unit describe the nature and handling office. Temporal fields record when complaints were entered, inspected, and resolved. The data can support analyses of complaint patterns by location, category, and outcome, response times, and building or neighborhood-level trends.

### corrupt+cc（交叉校验）

This dataset contains records of Department of Buildings complaints, with each row representing a single complaint identified by a unique complaint number and marked as either closed or active. It captures the complaint category, the address and building details including house number, street, zip code, building identification number, community board, and special district, along with the responsible unit. Key dates cover when the complaint was entered, inspected, and disposed of, plus a disposition code describing the outcome. The data can support analyses of complaint patterns by location, category, and response time, helping users understand building-related issues across neighborhoods and how quickly they are resolved.

---

## 10. [date_range] 列 `date_of_census`　—　2021-2026 -> 1984-1989

- 假信号 fake: `{'years': [1984, 1989]}`

- 真信号 true: `{'years': [2021, 2026]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single adults, and families with children, along with breakdowns by gender and family type. The date field serves as an aggregation key, while the remaining columns are demographic measurements. The data can support analyses of shelter population trends over time, comparisons across household types, and planning or research related to homelessness services.

### corrupt（注入错误，无校验）

This dataset contains shelter census records collected on 2000 days between March 1984 and August 1989, with no missing values in any of the 13 columns. Each row captures a daily snapshot of shelter use, including totals for adults, children, single men and women, and families with children, along with counts of adult families. The date column serves as the aggregation key, while the remaining columns are demographic measurements. The data can be used to study homelessness trends over time, compare shelter use across household types, and support planning or research on shelter capacity and demand.

### corrupt+cc（交叉校验）

This dataset contains shelter census records, with each row representing a daily count of people staying in shelters. It tracks totals for adults, children, single adults, and families with children, along with breakdowns by gender and family type. The census date serves as the aggregation key, while all other columns are demographic measurements. With two thousand records and no missing values, the data supports analysis of shelter population trends over time, including comparisons between single adults and families, and can inform resource planning and policy decisions for homelessness services.

---

## 11. [date_range] 列 `enteredon`　—　2026-2026 -> 1989-1989

- 假信号 fake: `{'years': [1989]}`

- 真信号 true: `{'years': [2026]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `True`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits between April and September 2026. Each record captures the event type, start and end times, entry date, and the streets where parking is held, along with the borough, community board, police precinct, and zip code. Permits are categorized by media type, such as television, film, theater, and commercial productions, with subcategories like episodic series and features. The data supports analysis of filming activity across New York City neighborhoods, including scheduling patterns, geographic concentration, and production types.

### corrupt（注入错误，无校验）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits across New York City's five boroughs. Each record captures event timing, parking restrictions, and location details down to community board, police precinct, and zip code, along with media categories like television, film, and commercials. The data supports analysis of filming activity patterns, neighborhood impact, and permit scheduling across the city. Records span dates in 2026, with most events concentrated in Manhattan, Brooklyn, and Queens.

### corrupt+cc（交叉校验）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits across New York City's five boroughs between April and September 2026. Each record captures the event type, start and end times, entry date, and the specific streets where parking is held, along with location details such as borough, community board, police precinct, and zip code. The category and subcategory fields describe the production type, most often television episodic series, film, theater, or commercials. The data can support analysis of filming activity, neighborhood impact, and permit scheduling across the city.

---

## 12. [date_range] 列 `established_date`　—　2018-2026 -> 1981-1989

- 假信号 fake: `{'years': [1981, 1989]}`

- 真信号 true: `{'years': [2018, 2026]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains civil service exam list records for 2,000 candidates, with each row representing a person's placement on a specific eligible list. It includes candidate names, adjusted final averages, job title codes and descriptions, agency information, and key dates such as publication, establishment, anniversary, and extension dates. Credit attributes for veterans, legacy, and residency are also captured, though most are sparsely populated. The data can be used to analyze civil service hiring lists, compare scores across job titles and agencies, track list timelines, and study how preference credits affect candidate rankings.

### corrupt（注入错误，无校验）

This dataset contains Civil Service List records for 2,000 individuals, capturing exam numbers, list numbers, candidate names, adjusted final averages, job titles, and hiring agencies. Each row links a candidate to a specific civil service exam and eligible list, with dates for publication, establishment, anniversary, and extension. The data supports analysis of civil service hiring, candidate rankings, and agency recruitment across roles such as Train Operator, Correction Officer, and Emergency Medical Specialist Trainee. Credit fields for veterans, legacy, and residency are mostly missing, so they offer limited analytical value.

### corrupt+cc（交叉校验）

This dataset contains Civil Service List records for 2,000 candidates, with each row representing a person's placement on an exam list. Key fields include exam and list numbers, candidate names, adjusted final averages, job title codes and descriptions, and agency information. Several date fields track when lists are published, established, reach their anniversary, and expire, while credit attributes such as veteran, legacy, and residency credits capture scoring adjustments. The data can support analysis of civil service hiring, exam outcomes, candidate rankings, and agency staffing needs, and it may help researchers or agencies examine how credits and list timing affect eligibility and appointment.

---

## 13. [date_range] 列 `expiration_date`　—　2026-2030 -> 1989-1993

- 假信号 fake: `{'years': [1989, 1993]}`

- 真信号 true: `{'years': [2026, 2030]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset lists 2,000 active For Hire Vehicle drivers, each identified by a unique license number and name. Every record shares the same driver type and wheelchair accessible vehicle training status, so these fields offer little variation. Expiration dates range from late 2026 to early 2030, which supports tracking when individual licenses remain valid. All records were updated on the same date and time, indicating a single snapshot of the registry. The data can be used to monitor driver credentials, identify upcoming license expirations, and analyze the active driver population for transportation planning and regulatory oversight.

### corrupt（注入错误，无校验）

This dataset lists 2,000 active For Hire Vehicle drivers, with each record identified by a unique license number and the driver's name. All drivers share the same type, For Hire Vehicle Driver, and all are marked as wheelchair accessible trained, so these fields offer no variation. The expiration dates span from 1989 to 1993, while the last update date and time are identical across all records, indicating a single snapshot. The data can support analysis of driver licensing, expiration tracking, and certification status, and may be useful for transportation agencies, fleet operators, or researchers studying driver records and credential validity.

### corrupt+cc（交叉校验）

This dataset lists 2,000 active For Hire Vehicle drivers, each identified by a unique license number and name. Every record shares the same driver type and wheelchair accessible vehicle training status, so the data mainly varies by license number, name, and expiration date. The expiration dates indicate when each driver's credential is valid, while the last updated fields show that all records were refreshed on the same day at the same time. The dataset can be used to look up individual drivers, check credential validity, and confirm wheelchair accessibility training. It also supports monitoring and maintaining an up-to-date roster of active drivers.

---

## 14. [date_range] 列 `lastupdate`　—　2026-2026 -> 1989-1989

- 假信号 fake: `{'years': [1989]}`

- 真信号 true: `{'years': [2026]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses. Each record shows whether requirements such as drug tests, WAV courses, defensive driving, driver exams, and medical clearance forms are complete or still needed, along with any other outstanding items. The data supports monitoring of licensing workflows, identifying incomplete applications, and analyzing approval or denial patterns over time. Application dates span from 1997 to 2026, while the last update field reflects a single snapshot date of November 24, 2026.

### corrupt（注入错误，无校验）

This dataset tracks driver application status records for a licensing agency, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses such as incomplete, approved, denied, or under review. Each record also shows whether requirements like drug tests, WAV courses, defensive driving, driver exams, medical clearance forms, and fingerprints are complete or still needed. The data can support monitoring of application backlogs, identifying common outstanding requirements, and analyzing approval trends over time. Application numbers uniquely identify each case, while dates and status fields allow tracking of progress through the licensing process.

### corrupt+cc（交叉校验）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses such as Incomplete, Approved - License Issued, Denied, Under Review, and Pending Fitness Interview. Each record also shows the completion state of requirements like drug tests, WAV courses, defensive driving, driver exams, medical clearance forms, and other items such as fingerprints or a DMV license copy. The data can support monitoring of licensing workflows, identifying common outstanding requirements, and analyzing approval timelines. Application dates span 1997 to 2026, and all records share a single last-update timestamp.

---

## 15. [date_range] 列 `start_date`　—　2022-2024 -> 1985-1987

- 假信号 fake: `{'years': [1985, 1987]}`

- 真信号 true: `{'years': [2022, 2024]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `True`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains air quality measurements for New York City, covering fine particles, nitrogen dioxide, and ozone across 2022 to 2024. Each row records a pollutant, measurement type such as annual, summer, or winter mean, the unit in parts per billion or micrograms per cubic meter, and a numeric value. Locations are described by geographic type, including community districts, United Hospital Fund neighborhoods, boroughs, and citywide, along with place names and join identifiers. The data can support comparisons of pollution levels across neighborhoods and years, tracking air quality trends, and identifying areas with higher exposure to harmful pollutants.

### corrupt（注入错误，无校验）

This dataset contains air quality measurements for New York City, covering fine particles, nitrogen dioxide, and ozone across 2022 to 2024. Each row records a pollutant, its measurement type such as annual, summer, or winter mean, the unit in parts per billion or micrograms per cubic meter, and a numeric value. Locations are described by geographic type, including community districts, United Hospital Fund neighborhoods, boroughs, and citywide totals, along with place names and join identifiers. The data can support comparisons of pollution levels across neighborhoods and years, tracking seasonal patterns, and informing environmental health research and policy decisions.

### corrupt+cc（交叉校验）

This air quality dataset contains 2,000 records covering three pollutants: fine particles (PM 2.5), nitrogen dioxide (NO2), and ozone (O3). Measurements are reported as annual, summer, and winter means, with values in micrograms per cubic meter or parts per billion. Each record links a pollutant measurement to a geographic area, identified by geographic type such as community district, UHF neighborhood, borough, or citywide, along with a place name and join identifier. Data cover the years 2022 through 2024, with a start date for each period. The numeric data value column ranges from about 5 to 43.4, averaging roughly 15. The message column is entirely empty. This dataset can support comparisons of air pollution levels across neighborhoods and over time, and can help identify areas with higher exposure to PM 2.5, NO2, or ozone for environmental health analysis and public reporting.

---

## 16. [date_range] 列 `temp_op_letter_expiration`　—　2024-2027 -> 1987-1990

- 假信号 fake: `{'years': [1987, 1990]}`

- 真信号 true: `{'years': [2024, 2027]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_date_range']

### clean（无错误）

This dataset contains 2,000 license applications filed with New York City, covering 35 columns that describe the applicant business, the license category, the application and closing dates, the current status, and the intake channel used. Each record identifies a business or individual by name and license number, classifies the request by business category, application type, and license type, and tracks its progress from submission to closure. Many rows also include detailed location information such as address, borough, community board, census tract, and coordinates, which supports geographic analysis. The data can be used to study licensing trends, approval outcomes, processing times, and the geographic distribution of licensed businesses across the city.

### corrupt（注入错误，无校验）

This dataset contains 2,000 license application records with 35 columns covering business identity, license category, application type, intake channel, submission and closure dates, status, and detailed location information. Applications span 2023 to 2026 and include categories such as Home Improvement Contractor, Sightseeing Guide, Tobacco Retail Dealer, and Stoop Line Stand, with statuses ranging from Approved and Closed to Denied and Submitted. Location fields include address details, borough, community board, council district, census geography, and coordinates, though roughly 40 percent of records lack geographic data. The dataset supports analyzing licensing trends, approval outcomes, processing times, and the geographic distribution of licensed businesses across New York City.

### corrupt+cc（交叉校验）

This dataset contains 2,000 license applications filed with New York City, with 35 columns covering business identity, license category, application type, intake channel, status, and dates. Each record links a business name and unique business ID to a license number and application ID, and most applications are renewals or new filings submitted online or in person. The data also includes contact details and detailed location information such as address, borough, community board, census tract, and coordinates, though many address fields are missing. The dataset can be used to analyze licensing trends, approval outcomes, processing times, and the geographic distribution of licensed businesses across the city.

---

## 17. [date_range] 列 `vehicle_year`　—　2004-2027 -> 1967-1990

- 假信号 fake: `{'years': [1967, 1990]}`

- 真信号 true: `{'years': [2004, 2027]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_range']

### clean（无错误）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, license plate, VIN, vehicle year, and license type, along with the driver's name and expiration date. Base information such as base name, type, phone number, website, and address is also provided, plus dates for certification and hack-up. Many fields have missing values, including permit license number, wheelchair accessibility, and vehicle type. The data can support research on for-hire vehicle fleets, base operators, vehicle characteristics, and licensing status.

### corrupt（注入错误，无校验）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, plate, VIN, vehicle year, and license type, plus the affiliated base's name, type, phone, website, and address. Dates such as expiration, certification, and hack-up appear alongside status and accessibility flags. Many fields are complete, though permit numbers, wheelchair accessibility, and vehicle type have notable gaps. The data supports filtering and comparing vehicles by base, vehicle year, and license status, and can help analyze fleet composition, accessibility, and base operations across active for-hire vehicles.

### corrupt+cc（交叉校验）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, driver name, license type, expiration date, DMV plate, VIN, vehicle year, and base information such as name, type, phone, website, and address. Several fields, including permit number, wheelchair accessibility, certification date, and hack-up date, are often missing. The data can support analysis of licensed vehicle fleets, base operators, vehicle characteristics, and expiration timelines, and may help with monitoring compliance, accessibility, and contact information for transportation services.

---

## 18. [date_range] 列 `year`　—　2007-2021 -> 1970-1984

- 假信号 fake: `{'years': [1970, 1984]}`

- 真信号 true: `{'years': [2007, 2021]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['sample_outside_range']

### clean（无错误）

This dataset covers mortality causes in New York City, with 2,000 rows and seven columns spanning the years 2007 to 2021. Each record describes deaths by leading cause, broken down by sex and race or ethnicity, and includes counts of deaths alongside death rates and age-adjusted death rates. The year, sex, and race or ethnicity fields serve as demographic grouping keys, while leading cause acts as a health condition classification. The three numeric measures capture healthcare outcomes, though the two rate fields are missing in about 17 percent of records. Researchers can use this data to study mortality trends, compare causes of death across demographic groups, and analyze disparities in death rates over time.

### corrupt（注入错误，无校验）

This dataset covers mortality causes in New York City, with 2,000 rows and seven columns. Each row records a year, a leading cause of death, and demographic breakdowns by sex and race or ethnicity, along with counts of deaths and death rates. The year field spans 1970 to 1984, and the data includes 42 distinct leading causes and eight race and ethnicity categories. Death rate and age-adjusted death rate values are missing in about 17 percent of rows. The demographic fields serve as aggregation keys, while deaths and the two rate measures provide healthcare measurements. This dataset can support analyses of mortality trends and disparities across causes and population groups in New York City.

### corrupt+cc（交叉校验）

This dataset covers mortality causes in New York City, with 2,000 rows and seven columns recording deaths by year, leading cause, sex, and race or ethnicity. Each row combines demographic aggregation keys with healthcare measurements, including death counts, death rates, and age-adjusted death rates. The year field spans 15 unique values, while leading cause covers 42 distinct conditions. Sex and race ethnicity appear in inconsistent formats, such as F and Female, so some cleaning may be needed. Death rate and age-adjusted death rate are missing in about 17 percent of rows. The dataset supports analyzing mortality trends and disparities across causes and population groups.

---

## 19. [scale] 列 `adj_fa`　—　x1000

- 假信号 fake: `{'numbers': [66000.0, 126000.0, 87690.0]}`

- 真信号 true: `{'numbers': [66.0, 126.0, 87.69]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains civil service exam list records for 2,000 candidates, with each row representing a person's placement on a specific eligible list. It includes candidate names, adjusted final averages, job title codes and descriptions, agency information, and key dates such as publication, establishment, anniversary, and extension dates. Credit attributes for veterans, legacy, and residency are also captured, though most are sparsely populated. The data can be used to analyze civil service hiring lists, compare scores across job titles and agencies, track list timelines, and study how preference credits affect candidate rankings.

### corrupt（注入错误，无校验）

This dataset contains civil service list records for 2,000 candidates, capturing exam numbers, list numbers, candidate names, adjusted final averages, job titles, and hiring agencies. Most listings fall under open competitive service, with additional agency-specific lists such as the Transit Authority, Fire Department, and Police Department. Dates track when lists were published, established, and when they expire or are extended. Credit fields flag veteran, legacy, and residency preferences, though these are sparsely populated. The data supports analysis of civil service hiring, candidate rankings, agency recruitment patterns, and how preference credits affect list placement over time.

### corrupt+cc（交叉校验）

This dataset contains civil service examination lists, with each row representing a candidate's placement on a list for a specific job title. Candidates are identified by name and exam and list numbers, while job titles and hiring agencies are captured through codes and descriptions. Scores and credit attributes such as veteran, legacy, and residency credits support ranking and scoring analysis. Several key dates track when lists are published, established, and extended. The data can be used to study civil service hiring patterns, compare candidate scores across job titles and agencies, and analyze how credits and list timing affect eligibility and ranking.

---

## 20. [scale] 列 `app_no`　—　x1000

- 假信号 fake: `{'numbers': [5922000000.0, 6161000000.0, 6156000000.0]}`

- 真信号 true: `{'numbers': [5922000.0, 6161000.0, 6156000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses. Each record shows whether requirements such as drug tests, WAV courses, defensive driving, driver exams, and medical clearance forms are complete or still needed, along with any other outstanding items. The data supports monitoring of licensing workflows, identifying incomplete applications, and analyzing approval or denial patterns over time. Application dates span from 1997 to 2026, while the last update field reflects a single snapshot date of November 24, 2026.

### corrupt（注入错误，无校验）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses such as Incomplete, Approved - License Issued, Denied, Under Review, and Pending Fitness Interview. Each record also shows whether requirements like drug tests, WAV courses, defensive driving, driver exams, medical clearance forms, and other items such as fingerprints or a DMV license copy are complete or still needed. Application dates span 1997 to 2026, and all records share a single last-update timestamp. The data can support monitoring of licensing backlogs, requirement completion, and application outcomes.

### corrupt+cc（交叉校验）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses. Each record shows whether requirements such as drug tests, WAV courses, defensive driving, driver exams, and medical clearance forms are complete or still needed, along with any other outstanding items. The data can be used to monitor application progress, identify common bottlenecks, and analyze approval and denial patterns over time. Application numbers serve as unique identifiers, while dates and status fields support tracking and reporting across the licensing process.

---

## 21. [scale] 列 `bin`　—　x1000

- 假信号 fake: `{'numbers': [1000000000.0, 5170000000.0, 3054000000.0]}`

- 真信号 true: `{'numbers': [1000000.0, 5170000.0, 3054000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains 2,000 license applications filed with New York City, covering 35 columns that describe the applicant business, the license category, the application and closing dates, the current status, and the intake channel used. Each record identifies a business or individual by name and license number, classifies the request by business category, application type, and license type, and tracks its progress from submission to closure. Many rows also include detailed location information such as address, borough, community board, census tract, and coordinates, which supports geographic analysis. The data can be used to study licensing trends, approval outcomes, processing times, and the geographic distribution of licensed businesses across the city.

### corrupt（注入错误，无校验）

This dataset contains 2,000 license application records with 35 columns covering business identity, license category, application type, intake channel, status, and key dates such as submission and closure. It includes detailed location information, from street addresses and boroughs to census tracts and coordinates, though some address and geographic fields have notable missing values. The data supports analysis of licensing activity across business categories, application outcomes, processing timelines, and geographic distribution. It can be used to study approval patterns, compare online versus walk-in submissions, and map licenses by neighborhood or council district.

### corrupt+cc（交叉校验）

This dataset contains 2,000 license applications filed with a New York City business licensing agency, with 35 columns covering application identifiers, business names and categories, application and license types, intake channel, submission and closing dates, status, and contact details. Each record also includes address and geographic information such as borough, community board, council district, census tract, and latitude and longitude, though these location fields are missing for roughly 40 percent of rows. The data can be used to analyze licensing activity by business category, application type, status, and location, and to study processing times between submission and closure.

---

## 22. [scale] 列 `block`　—　x1000

- 假信号 fake: `{'numbers': [10000.0, 16230000.0, 3328000.0]}`

- 真信号 true: `{'numbers': [10.0, 16230.0, 3328.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 records and 33 columns covering complaint details, building locations, and problem classifications. Each record includes a received date, problem and complaint identifiers, building and borough information, and a full address with post code, block, lot, and apartment. Complaints are categorized by unit type, space type, emergency level, major and minor category, and problem code, along with status dates and descriptions. Geographic fields such as latitude, longitude, council district, census tract, and neighborhood tabulation area support spatial analysis. The data can be used to study housing code violations, complaint patterns, response outcomes, and neighborhood-level housing conditions across the five boroughs.

### corrupt（注入错误，无校验）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 rows and 33 columns covering complaint details, building identifiers, and geographic locations. Each record includes timestamps for when a complaint was received and closed, along with classifications such as major and minor categories, problem codes, and emergency type. Location data spans boroughs, addresses, postal codes, community boards, council districts, census tracts, and latitude and longitude coordinates, enabling spatial analysis. The data can be used to study housing conditions, track complaint resolution times, identify problem hotspots across neighborhoods, and support policy or research on urban housing quality.

### corrupt+cc（交叉校验）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 records and 33 columns covering complaints received between January 2004 and December 2024. Each row captures a single housing problem, including the date received, building and complaint identifiers, borough, address details, and geographic coordinates. Complaints are classified by unit type, space type, emergency level, major and minor category, and problem code, and each includes status dates and a description of how the complaint was resolved. The data supports analysis of housing conditions, complaint patterns, and inspection outcomes across neighborhoods, and can help identify buildings or areas with recurring maintenance and safety issues.

---

## 23. [scale] 列 `cert_seq_no`　—　x1000

- 假信号 fake: `{'numbers': [1000.0, 1073000.0, 354200.0]}`

- 真信号 true: `{'numbers': [1073.0, 354.2]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset covers Civil Service Certification and contains 2,000 records across 21 columns, each row describing a certification list entry for a named individual at a government agency. The data identifies people by first name, middle initial, and last name, and links them to agencies such as the Department of Transportation and the Department of Health and Mental Hygiene, along with job titles like Computer Systems Manager and Cyber Security Analyst. Numeric fields capture salary, the number certified, the number requested, and available vacancies, while date fields record request, certification, and expiration dates. Two columns, reissue date and selection certification description, are entirely empty. The dataset can support analysis of certification volumes, agency hiring needs, and salary levels across civil service job titles.

### corrupt（注入错误，无校验）

This dataset covers civil service certification records, with 2,000 rows and 21 columns describing certification lists issued by New York City agencies. Each row identifies a candidate by name and links them to an exam, a job title, an agency, and a certification sequence number used for ranking. Salary, request, issue, and expiration dates, along with counts of certified candidates, requested candidates, and vacancies, are included. Two columns, reissue date and selection certification description, are entirely empty. The data supports analysis of hiring demand across agencies and titles, certification timing, and candidate list sizes.

### corrupt+cc（交叉校验）

This dataset covers Civil Service Certification and contains 2,000 records with 21 columns describing certification lists issued by New York City agencies. Each row identifies a candidate by name and links them to an exam number, list number, agency, job title, salary, and certification dates. The data includes counts of certified candidates, requested candidates, and vacancies, along with a provisional replacement flag. Two columns, reissue date and selection certification description, are entirely empty. The dataset can be used to analyze hiring demand across agencies and job titles, compare salaries, track certification timelines, and study how many candidates are certified versus requested for each list.

---

## 24. [scale] 列 `cnt`　—　x1000

- 假信号 fake: `{'numbers': [10000.0, 446000.0, 28610.0]}`

- 真信号 true: `{'numbers': [10.0, 446.0, 28.61]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset captures baby name trends across birth years, genders, and ethnic groups, with two thousand rows covering the years 2020 and 2021. Each record identifies a name along with its count and rank, where counts range from 10 to 446 and ranks span 1 to 91. The data includes four ethnic categories, with White Non Hispanic, Hispanic, Asian and Pacific Islander, and Black Non Hispanic represented. Birth year, gender, and ethnicity serve as aggregation keys, while name acts as an identifier and count and rank provide measurement and ranking information. This dataset can be used to analyze popular baby names, compare naming patterns across demographic groups, and track shifts in name popularity over time.

### corrupt（注入错误，无校验）

This dataset captures baby name trends across birth years, gender, and ethnicity, with two thousand rows covering births in 2020 and 2021. Each record lists a first name along with its count and rank, and the data breaks down by gender and four ethnicity categories, including White Non Hispanic, Hispanic, Asian and Pacific Islander, and Black Non Hispanic. The name field is highly varied, with over a thousand distinct names, while counts range widely and ranks span from first to ninety-first place. The columns serve as demographic aggregation keys for year, gender, and ethnicity, with name acting as an identifier and count and rank providing measurements and scoring. This dataset can be used to explore naming popularity, compare name choices across demographic groups, and track shifts in baby name trends over time.

### corrupt+cc（交叉校验）

This dataset captures baby name trends across birth years 2020 and 2021, with two thousand records covering six columns. Each row combines a birth year, gender, and ethnicity with a specific name, along with a count and a rank. The birth year serves as an aggregation key, while gender and ethnicity also act as grouping dimensions, and the name functions as an identifier. The count column provides a measurement of how often a name occurs, and the rank column scores names relative to others. With this structure, the dataset supports analyzing how name popularity varies by year, gender, and ethnic group, and comparing rankings across these demographic categories.

---

## 25. [scale] 列 `communityboard`　—　x1000

- 假信号 fake: `{'numbers': [101000.0, 481000.0, 257600.0]}`

- 真信号 true: `{'numbers': [101.0, 481.0, 257.6]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset describes Parks Permit Areas, with 2,000 rows and 18 columns covering designated areas within New York City parks. Each record captures an area's size in acres, its type such as playground, lawn, or sidewalk, and its name, along with administrative locations including borough, community board, council district, park district, precinct, and zip code. The multipolygon column provides the geographic boundary of each area. The data can be used to locate and map permit areas, compare area sizes and types across districts, and support planning, permitting, and park management decisions.

### corrupt（注入错误，无校验）

This dataset describes Parks Permit Areas, with 2,000 rows and 18 columns covering designated areas within New York City parks. Each record captures an area's size in acres, its type such as playground, lawn, or sidewalk, and its name, along with administrative locations including borough, community board, council district, park district, precinct, and zip code. The multipolygon column provides the geographic boundary of each area. The data can be used to locate and compare permit areas, analyze park space by type and district, and support planning, mapping, and permit management.

### corrupt+cc（交叉校验）

This dataset describes Parks Permit Areas, with 2,000 rows and 18 columns covering designated areas within New York City parks. Each record captures an area's size in acres, its type such as playground, lawn, or dog run, and its name, along with administrative and geographic identifiers including borough, park district, community board, council district, precinct, and zip code. A multipolygon column provides the precise geometry of each area. The data can be used to locate and map permit areas, compare area sizes and types across districts, and support planning, permitting, and park management decisions.

---

## 26. [scale] 列 `complaint_number`　—　x1000

- 假信号 fake: `{'numbers': [1001000000.0, 5200000000.0, 3199000000.0]}`

- 真信号 true: `{'numbers': [1001000.0, 5200000.0, 3199000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, location details, complaint categories, and inspection and disposition outcomes. Each complaint has a unique number, and status is either closed or active. Location fields include house number, street, ZIP code, building identification number, community board, and special district, while dates track when complaints were entered, inspected, and resolved. The data can support analyses of complaint patterns by location, category, and response time, and can help identify trends in building-related issues across neighborhoods and administrative districts.

### corrupt（注入错误，无校验）

This dataset contains 2,000 records of DOB complaints, with 15 columns covering complaint identifiers, status, dates, addresses, and inspection outcomes. Each complaint has a unique number, and status is either CLOSED or ACTIVE. Dates span from 1989 to 2026, and locations are described through house number, street, zip code, building identifier, and community board. Most special district values are missing. The data can support analyses of complaint volume, resolution times, inspection patterns, and geographic distribution across New York City. It is useful for tracking building-related complaints, comparing outcomes by category or borough, and studying trends over time.

### corrupt+cc（交叉校验）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, dates, addresses, and inspection outcomes. Each complaint has a unique number, and status is either closed or active. The data includes the date a complaint was entered, the building address with house number, street, ZIP code, and building identification number, plus community board and special district details. Complaint categories, responsible units, disposition codes, and inspection and disposition dates are also recorded. The dataset can be used to analyze complaint patterns, response times, and outcomes across buildings and neighborhoods, and to study how complaints move from filing through inspection to resolution.

---

## 27. [scale] 列 `council_district`　—　x1000

- 假信号 fake: `{'numbers': [1000.0, 51000.0, 21510.0]}`

- 真信号 true: `{'numbers': [51.0, 21.51]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains ICAP business certification records, with 681 rows and 16 columns spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details, along with the business address state and zip code. Geographic fields such as borough, council district, census tract, latitude, longitude, building and parcel identifiers, and neighborhood names support location-based analysis, though roughly 42 percent of these spatial fields are missing. The data can be used to map certified businesses across New York City neighborhoods, analyze certification trends over time, and support planning or outreach by district and community board.

### corrupt（注入错误，无校验）

This dataset contains 681 records of ICAP business certifications spanning March 2023 through March 2026, with each row identifying a contracting company, its site address, and contact details such as representative phone numbers. Companies are based across 26 states, though New York dominates, and about 58 percent of records include precise geographic details like borough, latitude and longitude, census tract, council district, and building and parcel identifiers. The data supports mapping certification activity, analyzing geographic and neighborhood-level patterns, and identifying contractors by location or trade. It can help agencies, researchers, and businesses track certified firms, assess coverage across districts, and support procurement or outreach decisions.

### corrupt+cc（交叉校验）

This dataset contains ICAP business certification records, with 681 rows spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details such as a representative phone number, alongside the company's business address state and zip code. Roughly 58 percent of records include detailed New York City location data, including borough, census block, latitude and longitude, council district, building and parcel identifiers, census tract, and neighborhood tabulation area. The data can support analysis of certified businesses by location, industry, and time, helping users map business activity, compare boroughs, and study certification trends across neighborhoods.

---

## 28. [scale] 列 `eventid`　—　x1000

- 假信号 fake: `{'numbers': [937700000.0, 971400000.0, 956300000.0]}`

- 真信号 true: `{'numbers': [937700.0, 971400.0, 956300.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits between April and September 2026. Each record captures the event type, start and end times, entry date, and the streets where parking is held, along with the borough, community board, police precinct, and zip code. Permits are categorized by media type, such as television, film, theater, and commercial productions, with subcategories like episodic series and features. The data supports analysis of filming activity across New York City neighborhoods, including scheduling patterns, geographic concentration, and production types.

### corrupt（注入错误，无校验）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events from April to September 2026. Each row captures an event's type, such as shooting or rigging permits, along with start and end times, entry date, and the streets where parking is held. Records also include location details like borough, community board, police precinct, and zip code, plus media categories such as television, film, and theater. The data supports analyzing filming activity across New York City neighborhoods, identifying permit patterns by borough or production type, and understanding where and when street closures occur.

### corrupt+cc（交叉校验）

This dataset contains 2,000 film and television production permits issued by the Mayor's Office of Media & Entertainment, covering events from April to September 2026. Each record captures the event type, such as shooting or rigging permits, along with start and end times, the date it was entered, and the specific streets where parking is held. Location details include borough, community board, police precinct, and zip code, while category and subcategory fields describe the production type, such as episodic series or feature films. The data can support analysis of filming activity across neighborhoods, permit timing, and production trends by area.

---

## 29. [scale] 列 `incidentcount`　—　x1000

- 假信号 fake: `{'numbers': [2000.0, 47700000.0, 3919000.0]}`

- 真信号 true: `{'numbers': [2.0, 47700.0, 3919.0]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset covers FDNY response times, recording monthly incident counts and average response times across New York City. Each row combines a year and month with an incident classification, such as structural fires or medical emergencies, and an incident borough, including a citywide total. The data spans 48 months and seven incident classifications across six borough areas, with incident counts ranging from 2 to 47,700 and a mean of about 3,919. Average response time is stored as text in minutes and seconds. The dataset can be used to compare response times and incident volumes across boroughs, incident types, and time periods.

### corrupt（注入错误，无校验）

This dataset covers FDNY response times and contains 2,000 rows across five columns: yearmonth, incidentclassification, incidentborough, incidentcount, and averageresponsetime. It spans 48 months and seven incident classifications, such as structural fires, medical emergencies, and false alarms, across six boroughs including Citywide, Manhattan, and the Bronx. Incident counts range from 2,000 to about 47.7 million, while average response times are recorded as text values at minute resolution. The data can be used to compare response times and incident volumes by month, incident type, and borough, supporting analysis of public safety performance and trends over time.

### corrupt+cc（交叉校验）

This dataset covers FDNY response times, with 2,000 rows recording monthly incident counts and average response times. Each row combines a year and month with an incident classification, such as structural fires, medical emergencies, or false alarms, and an incident borough, which may be a specific borough or citywide. Incident counts are whole numbers, while average response times are given as minute-and-second values. The data spans 48 months and seven incident classifications across six borough locations. It can be used to compare response times and incident volumes across boroughs, incident types, and time periods, and to track trends in fire and emergency response performance.

---

## 30. [scale] 列 `indicator_id`　—　x1000

- 假信号 fake: `{'numbers': [1425000.0, 1435000.0, 1430000.0]}`

- 真信号 true: `{'numbers': [1425.0, 1435.0, 1430.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains air quality measurements for New York City, covering fine particles, nitrogen dioxide, and ozone across 2022 to 2024. Each row records a pollutant, measurement type such as annual, summer, or winter mean, the unit in parts per billion or micrograms per cubic meter, and a numeric value. Locations are described by geographic type, including community districts, United Hospital Fund neighborhoods, boroughs, and citywide, along with place names and join identifiers. The data can support comparisons of pollution levels across neighborhoods and years, tracking air quality trends, and identifying areas with higher exposure to harmful pollutants.

### corrupt（注入错误，无校验）

This dataset contains air quality measurements for New York City, covering fine particles (PM 2.5), nitrogen dioxide (NO2), and ozone (O3) across annual, summer, and winter averaging periods from 2022 to 2024. Each row pairs a pollutant and measurement type with a geographic area, such as a community district, neighborhood, borough, or citywide total, and reports the concentration in parts per billion or micrograms per cubic meter. The data can support comparisons of pollution levels across neighborhoods and years, identification of areas with elevated concentrations, and analysis of seasonal patterns in air quality.

### corrupt+cc（交叉校验）

This dataset contains air quality measurements for New York City, covering fine particles (PM 2.5), nitrogen dioxide (NO2), and ozone (O3) across 2022 to 2024. Each of the 2,000 rows records an annual, summer, or winter mean value in micrograms per cubic meter or parts per billion, linked to a specific neighborhood, community district, borough, or citywide area. The data can support comparisons of pollution levels across locations and years, tracking seasonal patterns, and identifying areas with higher exposure. The message column is entirely empty and can be ignored.

---

## 31. [scale] 列 `latitude`　—　x1000

- 假信号 fake: `{'numbers': [40510.0, 40900.0, 40730.0]}`

- 真信号 true: `{'numbers': [40.51, 40.9, 40.73]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['coordinate_out_of_bounds', 'degrees_out_of_bounds', 'magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest details, offense descriptions, law categories, borough and precinct locations, and demographic information about arrested individuals. Each record includes precise geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data supports analyses of crime patterns by offense type, location, and demographics, and can be used by researchers, policymakers, and analysts to study arrest trends, allocate resources, and examine the geographic and demographic distribution of arrests over time.

### corrupt（注入错误，无校验）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest details, offense descriptions, law codes, borough and precinct locations, and demographic information about arrested individuals. Each record includes precise geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data supports analyses of crime patterns by offense type, location, and demographics, and can be used by researchers, policymakers, and the public to study arrest trends, allocate resources, and examine the distribution of enforcement activity across boroughs and precincts.

### corrupt+cc（交叉校验）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest details, offense descriptions, legal classifications, borough and precinct locations, and demographic information about arrested individuals such as age group, sex, and race. Each record includes geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data can support analyses of crime patterns by offense type, location, and demographics, and may be useful for researchers, policymakers, and analysts studying law enforcement activity, resource allocation, and public safety trends across boroughs and precincts.

---

## 32. [scale] 列 `latitude`　—　x1000

- 假信号 fake: `{'numbers': [40520.0, 40910.0, 40730.0]}`

- 真信号 true: `{'numbers': [40.52, 40.91, 40.73]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['coordinate_out_of_bounds', 'degrees_out_of_bounds', 'magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning December 28 to December 31, 2025, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. It also includes geographic coordinates and point geometry for mapping arrest locations. The data supports analysis of crime patterns by offense type, location, and demographics, and can be used for mapping, trend exploration, and law enforcement research.

### corrupt（注入错误，无校验）

This dataset contains 2,000 NYPD arrest records spanning December 28 to December 31, 2025, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, boroughs, precincts, jurisdiction codes, and demographic details such as age group, sex, and race. Each record also includes geographic coordinates and point geometry for mapping arrest locations. The data supports analysis of crime patterns by offense type, location, and demographics, and can be used for mapping, trend exploration, and law enforcement research.

### corrupt+cc（交叉校验）

This dataset contains NYPD arrest records covering a four-day period from December 28 to December 31, 2025, with 2,000 rows and 19 columns. Each row represents a single arrest and includes an arrest key, date, offense and law codes, descriptions, borough, precinct, jurisdiction, and demographic details such as age group, sex, and race. Geographic coordinates and point geometry allow mapping of arrest locations. The data can support analyses of crime patterns, offense types, and demographic breakdowns across precincts and boroughs, and may be useful for law enforcement research, public safety reporting, and spatial analysis of arrests in New York City.

---

## 33. [scale] 列 `license_number`　—　x1000

- 假信号 fake: `{'numbers': [349600000.0, 6159000000.0, 5495000000.0]}`

- 真信号 true: `{'numbers': [349600.0, 6159000.0, 5495000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset lists 2,000 active For Hire Vehicle drivers, each identified by a unique license number and name. Every record shares the same driver type and wheelchair accessible vehicle training status, so these fields offer little variation. Expiration dates range from late 2026 to early 2030, which supports tracking when individual licenses remain valid. All records were updated on the same date and time, indicating a single snapshot of the registry. The data can be used to monitor driver credentials, identify upcoming license expirations, and analyze the active driver population for transportation planning and regulatory oversight.

### corrupt（注入错误，无校验）

This dataset lists active For Hire Vehicle drivers, with 2,000 records and seven columns. Each row identifies a driver by license number and name, along with the driver type, expiration date, and wheelchair accessible vehicle training status. All drivers in this sample are classified as For Hire Vehicle Drivers and are marked as WAV trained, and the records were last updated on November 24, 2026, at 14:00. The data can support tracking driver credentials, monitoring expiration dates, and confirming accessibility training. It is useful for transportation agencies, regulators, and researchers studying driver licensing and fleet accessibility.

### corrupt+cc（交叉校验）

This dataset lists active For Hire Vehicle drivers, with each row representing one licensed driver identified by a unique license number and name. All records share the same driver type and wheelchair accessible vehicle training status, and expiration dates range from late 2026 through early 2030. The data was last updated on a single date at 14:00, so it reflects a snapshot in time. The dataset can be used to look up driver credentials, check license expiration and training status, and support transportation planning or regulatory oversight.

---

## 34. [scale] 列 `number_of_cyclist_injured`　—　x1000

- 假信号 fake: `{'numbers': [2000.0, 50.5]}`

- 真信号 true: `{'numbers': [2.0]}`

- 正则检测：corrupt 出现假信号? `True` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset contains 2,000 motor vehicle collision records from New York City, covering crashes between November 13 and November 21, 2026. Each record captures the date, time, borough, zip code, coordinates, and street names of the incident, along with counts of persons, pedestrians, cyclists, and motorists injured or killed. It also includes up to five contributing factors and vehicle types per collision, plus a unique collision identifier. Location fields support mapping and spatial analysis, while categorical fields enable classification of causes and vehicles. The data can be used to analyze crash patterns, identify high-risk locations and times, study contributing factors, and support traffic safety planning and policy decisions.

### corrupt（注入错误，无校验）

This dataset contains records of motor vehicle collisions, with 2,000 rows and 29 columns covering crashes from November 13 to November 21, 2026. Each record captures the date, time, borough, zip code, coordinates, and street names of the crash, along with counts of persons, pedestrians, cyclists, and motorists injured or killed. It also includes contributing factors and vehicle types for up to five vehicles, plus a unique collision identifier. The data can support traffic safety analysis, such as identifying high-risk locations, common contributing factors, and patterns in injuries across boroughs and times of day.

### corrupt+cc（交叉校验）

This dataset records motor vehicle collisions in New York City, with each row representing a single crash identified by a unique collision ID. It captures when and where crashes occurred through date, time, borough, zip code, coordinates, and street names, and it quantifies harm using counts of persons, pedestrians, cyclists, and motorists injured or killed. Contributing factors and vehicle types are recorded for up to five vehicles per crash. Many location and secondary vehicle fields are missing, so coverage varies by column. The data supports traffic safety analysis, such as identifying high-risk locations, common crash causes, and injury patterns over time.

---

## 35. [scale] 列 `nys_assembly`　—　x1000

- 假信号 fake: `{'numbers': [23000.0, 234100000000000.0, 119200000000.0]}`

- 真信号 true: `{'numbers': [23.0, 234100000000.0, 119200000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, borough, and park classification, along with identifiers and administrative details such as community board, council district, and jurisdiction. The data also provides geographic context through police precinct, political districts, ZIP code, and a multipolygon geometry field, making it suitable for mapping and spatial analysis. Acquisition dates span from 1686 to 2025, and parcel sizes range from very small strips to large parks. The dataset can support research on parkland ownership, land acquisition trends, and park distribution across New York City.

### corrupt（注入错误，无校验）

This dataset contains records about NYC Parks properties, with 2,000 rows and 33 columns covering details such as acquisition dates, acreage, addresses, boroughs, and park classifications. Each property is identified by names, identifiers, and geographic coordinates, and is linked to administrative areas including community boards, council districts, police precincts, and political districts. The data also includes status indicators like permit and waterfront flags. Acquisition dates span from 1686 to 2025, and parcel sizes range from very small strips to large parks over 2,700 acres. This dataset can support mapping and analysis of parkland, land acquisition trends, and park distribution across New York City neighborhoods.

### corrupt+cc（交叉校验）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, location, and a multipolygon geometry, along with administrative details such as community board, council district, police precinct, and congressional, assembly, and senate districts. Categorical fields like type category, subcategory, and jurisdiction classify each site, while flags such as mapped, permit, and waterfront indicate status. The data supports mapping and analyzing parkland, tracking acquisitions over time, and examining how parks are distributed across districts and neighborhoods.

---

## 36. [scale] 列 `of_students_over_five_active`　—　x1000

- 假信号 fake: `{'numbers': [50000.0, 822600000.0, 1039000.0]}`

- 真信号 true: `{'numbers': [50.0, 822600.0, 1039.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row records the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding vaccination rates. The data includes both counts and rates, with rates averaging about 0.55 for at least one dose and 0.46 for full vaccination. Because it combines school identifiers with healthcare measures, the dataset can support analyses of vaccination coverage across schools and districts, comparisons between schools, and identification of gaps in student immunization.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one vaccine dose, and the number fully vaccinated, alongside the corresponding rates. The data includes counts and rates for healthcare measures, plus an education identifier for each school. Vaccination rates range from about 0.12 to 0.94 for at least one dose and 0.10 to 0.93 for full vaccination. The dataset can be used to compare vaccination coverage across schools, identify schools with low rates, and support public health and education planning.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates. The rate columns range from about 0.10 to 0.94, with average rates near 0.55 for at least one dose and 0.46 for full vaccination. The data can support comparisons of vaccination coverage between schools and help identify schools with lower uptake. It may be useful for public health monitoring, education planning, and outreach efforts aimed at improving student vaccination.

---

## 37. [scale] 列 `of_students_w_at_least_one`　—　x1000

- 假信号 fake: `{'numbers': [12000.0, 495700000.0, 625900.0]}`

- 真信号 true: `{'numbers': [12.0, 495700.0, 625.9]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The counts vary widely between schools, while the rate columns range from roughly 0.1 to 0.95. The data can be used to compare vaccination coverage across schools, identify schools with low uptake, and support public health or education planning around student immunization.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each record reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, along with the corresponding rates. The counts vary widely between schools, while the rates range from about 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination. The data combines education and healthcare measures, linking school identifiers to vaccination counts and rates. It can be used to compare vaccination coverage across schools and to identify schools with lower uptake.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row records the number of students over five who are active, the number with at least one vaccine dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The rate columns range from roughly 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with means near 0.56 and 0.47 respectively. The data can support comparisons of vaccination coverage between schools and help identify schools with lower uptake for public health outreach.

---

## 38. [scale] 列 `of_students_w_at_least_one`　—　x1000

- 假信号 fake: `{'numbers': [15000.0, 502700000.0, 634700.0]}`

- 真信号 true: `{'numbers': [15.0, 502700.0, 634.7]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, with each row identified by a school DBN code and no missing values in any of the six columns. It reports counts of students over five who are active and those with at least one dose, alongside the corresponding rates, plus counts and rates for fully vaccinated students. The rate columns range from 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with means near 0.57 and 0.49. The data can support comparisons of vaccination coverage across schools and districts, and help identify schools with lower uptake.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes that include borough and district information. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, along with the corresponding rates. The rate columns range from 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with average rates near 0.57 and 0.49 respectively. The count columns show wide variation between schools. The data can support comparisons of vaccination coverage across schools and districts and help identify schools with lower vaccination rates.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, with each row identified by a school DBN code and no missing values in any of the six columns. It reports counts of active students over five, students with at least one dose, and fully vaccinated students, alongside the corresponding rates. The rate columns range from 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with averages of about 0.57 and 0.49. The school identifier includes borough and district information, and the remaining columns are education and healthcare measurements. The data can support comparisons of vaccination coverage across schools and districts.

---

## 39. [scale] 列 `total_children_in_shelter`　—　x1000

- 假信号 fake: `{'numbers': [14270000.0, 33470000.0, 25570000.0]}`

- 真信号 true: `{'numbers': [14270.0, 33470.0, 25570.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single adults, and families with children, along with breakdowns by gender and family type. The date field serves as an aggregation key, while the remaining columns are demographic measurements. The data can support analyses of shelter population trends over time, comparisons across household types, and planning or research related to homelessness services.

### corrupt（注入错误，无校验）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values across its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single men and women, and families with children, along with counts of adult families. The date field serves as an aggregation key, while the remaining columns are demographic measurements. Because the data track shelter occupancy over time, it can support analyses of trends, capacity planning, and comparisons across household types for policymakers and service providers.

### corrupt+cc（交叉校验）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single adults, and families with children, broken down by men, women, and family composition. The date field serves as an aggregation key, while the remaining columns are demographic measurements. Typical counts range from roughly 30,000 to 56,000 adults and 44,000 to 89,000 total individuals. The data can support trend analysis, capacity planning, and demographic research on sheltered populations over time.

---

## 40. [scale] 列 `vehicle_license_number`　—　x1000

- 假信号 fake: `{'numbers': [5007000000.0, 6160000000.0, 5837000000.0]}`

- 真信号 true: `{'numbers': [5007000.0, 6160000.0, 5837000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, license plate, VIN, vehicle year, and license type, along with the driver's name and expiration date. Base information such as base name, type, phone number, website, and address is also provided, plus dates for certification and hack-up. Many fields have missing values, including permit license number, wheelchair accessibility, and vehicle type. The data can support research on for-hire vehicle fleets, base operators, vehicle characteristics, and licensing status.

### corrupt（注入错误，无校验）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a unique vehicle license number, license plate, VIN, vehicle year, and license type, along with the driver's name and expiration date. Base information such as base name, type, phone number, website, and address is also provided, though some fields like permit number and wheelchair accessibility are often missing. The data can be used to identify licensed for-hire vehicles, compare vehicle types and model years, and contact or locate operating bases.

### corrupt+cc（交叉校验）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base organization details. Each record includes a vehicle license number, driver name, license type, expiration date, DMV plate, VIN, vehicle year, and base name, number, and type. Contact details such as base telephone, website, and address are also provided, along with dates for certification and hack-up. Many fields are incomplete, including permit license number, wheelchair accessibility, and vehicle classification. The data can support research on licensed for-hire fleets, vehicle characteristics, and base operators, and help users filter or compare active vehicles by type, year, or expiration.

---

## 41. [scale] 列 `x`　—　x1000

- 假信号 fake: `{'numbers': [-73980.0, -73950.0, -73970.0]}`

- 真信号 true: `{'numbers': [-73.98, -73.95, -73.97]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['magnitude_mismatch', 'sample_outside_range']

### clean（无错误）

This dataset contains 2,000 records of squirrel observations from the Squirrel Census, with 31 columns covering location, time, physical traits, and behavior. Each row represents one sighting, identified by a unique squirrel ID, with coordinates and hectare grid cells for spatial analysis. Temporal details include the date and whether the sighting occurred in the morning or afternoon. Observers recorded age, fur color, and whether squirrels were running, chasing, climbing, eating, or foraging, along with vocalizations and tail movements. Many text fields, such as color notes and other interactions, are sparsely filled. The data can support studies of urban squirrel behavior, habitat use, and activity patterns.

### corrupt（注入错误，无校验）

This dataset contains 2,000 records of squirrel observations from the Squirrel Census, with 31 columns covering location, time, physical traits, and behavior. Each row describes one sighting, identified by a unique squirrel ID, with coordinates and hectare grid cells for location, plus shift and date for timing. Observers recorded age, fur colors, and whether squirrels were running, chasing, climbing, eating, or foraging, along with vocalizations like kuks and quaas and tail movements. Many text fields, such as color notes and other activities, are sparsely filled. The data can support studies of urban squirrel behavior, habitat use, and activity patterns across time and space.

### corrupt+cc（交叉校验）

This dataset contains 2,000 records of squirrel observations from a census, with 31 columns covering location, time, physical traits, behavior, and interactions. Each row represents one sighting, identified by a unique squirrel ID and positioned using coordinates, hectare grid cells, and vertical location details. Observers recorded the date and half-day shift, age, fur colors, and whether squirrels were running, chasing, climbing, eating, foraging, or making sounds such as kuks, quaas, and moans. Additional fields capture tail movements and reactions to observers. The data can support studies of squirrel behavior, habitat use, and activity patterns across time and space.

---

## 42. [unit] 列 `acres`　—　acres -> kilograms

- 假信号 fake: `{'terms': ['kilograms?|\\bkg\\b']}`

- 真信号 true: `{'terms': ['\\bacres?\\b']}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=False  rules=[]

### clean（无错误）

This dataset describes Parks Permit Areas, with 2,000 rows and 18 columns covering designated areas within New York City parks. Each record captures an area's size in acres, its type such as playground, lawn, or sidewalk, and its name, along with administrative locations including borough, community board, council district, park district, precinct, and zip code. The multipolygon column provides the geographic boundary of each area. The data can be used to locate and map permit areas, compare area sizes and types across districts, and support planning, permitting, and park management decisions.

### corrupt（注入错误，无校验）

This dataset describes parks permit areas across New York City, with each row representing a designated area such as a playground, lawn, dog run, or sidewalk within a park. It includes the acreage of each area, its classification, and the park or property name, along with administrative locations like borough, community board, council district, park district, and zip code. Each record also carries identifiers and a multipolygon geometry defining the area's boundaries. The data can be used to map and analyze park spaces, compare area types and sizes across districts, and support planning or permitting decisions.

### corrupt+cc（交叉校验）

This dataset describes parks permit areas across New York City, with each row representing a designated area such as a playground, lawn, dog run, or sidewalk within a park. It includes the acreage of each area, its classification, and the park or property name, along with administrative locations like borough, community board, council district, park district, and zip code. Each record also carries identifiers and a multipolygon geometry defining the area's boundaries. The data can be used to map and analyze park spaces, compare area types and sizes across districts, and support planning or permitting decisions.

---

## 43. [unit] 列 `adj_fa`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains civil service exam list records for 2,000 candidates, with each row representing a person's placement on a specific eligible list. It includes candidate names, adjusted final averages, job title codes and descriptions, agency information, and key dates such as publication, establishment, anniversary, and extension dates. Credit attributes for veterans, legacy, and residency are also captured, though most are sparsely populated. The data can be used to analyze civil service hiring lists, compare scores across job titles and agencies, track list timelines, and study how preference credits affect candidate rankings.

### corrupt（注入错误，无校验）

This dataset contains Civil Service List records, with 2,000 rows and 20 columns covering exam numbers, list numbers, candidate names, adjusted scores, job titles, agencies, key dates, and credit attributes. Each row represents a candidate's placement on a civil service list, including identifiers such as exam and list numbers, demographic name fields, and ranking scores. Temporal fields track published, established, anniversary, and extension dates, while credit columns flag veteran, legacy, and residency preferences. The data supports analyzing hiring lists, candidate rankings, agency distribution, and credit usage across civil service exams.

### corrupt+cc（交叉校验）

This dataset contains Civil Service List records, with each row representing an individual candidate on a civil service examination list. Candidates are identified by exam number, list number, and name, and are linked to a job title code and description, such as Train Operator or Correction Officer, along with the hiring agency. The adjusted final average score supports ranking and scoring, while several date fields capture when lists are published, established, reach their anniversary, or are extended. Credit attributes such as veteran, legacy, and residency credits further inform scoring. The dataset can be used to analyze civil service hiring, candidate rankings, agency staffing needs, and list timelines.

---

## 44. [unit] 列 `app_no`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses. Each record shows whether requirements such as drug tests, WAV courses, defensive driving, driver exams, and medical clearance forms are complete or still needed, along with any other outstanding items. The data supports monitoring of licensing workflows, identifying incomplete applications, and analyzing approval or denial patterns over time. Application dates span from 1997 to 2026, while the last update field reflects a single snapshot date of November 24, 2026.

### corrupt（注入错误，无校验）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses. Each record shows whether requirements such as drug tests, WAV courses, defensive driving, driver exams, and medical clearance forms are complete, needed, or not applicable, along with any other outstanding items. The data can be used to monitor application progress, identify common bottlenecks, and analyze approval and denial patterns over time. Application numbers serve as unique identifiers, while dates and status fields support tracking and classification across the licensing process.

### corrupt+cc（交叉校验）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses. Each record shows whether requirements such as drug tests, WAV courses, defensive driving, driver exams, and medical clearance forms are complete, needed, or not applicable, along with any outstanding items like fingerprints or a DMV license copy. The data can be used to monitor application progress, identify common missing requirements, and analyze approval and denial patterns over time. Records span application dates from 1997 to 2026, with a single last-update timestamp of November 24, 2026.

---

## 45. [unit] 列 `bin`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, location details, complaint categories, and inspection and disposition outcomes. Each complaint has a unique number, and status is either closed or active. Location fields include house number, street, ZIP code, building identification number, community board, and special district, while dates track when complaints were entered, inspected, and resolved. The data can support analyses of complaint patterns by location, category, and response time, and can help identify trends in building-related issues across neighborhoods and administrative districts.

### corrupt（注入错误，无校验）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, dates, addresses, and inspection outcomes. Each complaint has a unique number, and status is either closed or active. The data includes location details such as house number, street, zip code, building identification number, community board, and special district, along with complaint category and the organizational unit handling it. Temporal fields track when complaints were entered, inspected, and disposed of, though the dobrundate column holds a single constant value. The dataset can support analysis of complaint patterns, response times, and building code enforcement across New York City neighborhoods.

### corrupt+cc（交叉校验）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, location details, complaint categories, and inspection and disposition dates. Each complaint has a unique number, and status is either closed or active. Location fields include house number, street, ZIP code, building identification number, community board, and special district, while complaint category and unit describe the nature and organizational handling of each case. The data supports tracking complaint resolution timelines, analyzing complaint patterns by location and category, and examining inspection and disposition outcomes across New York City.

---

## 46. [unit] 列 `community_board`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains 2,000 license applications filed with New York City, covering 35 columns that describe the applicant business, the license category, the application and closing dates, the current status, and the intake channel used. Each record identifies a business or individual by name and license number, classifies the request by business category, application type, and license type, and tracks its progress from submission to closure. Many rows also include detailed location information such as address, borough, community board, census tract, and coordinates, which supports geographic analysis. The data can be used to study licensing trends, approval outcomes, processing times, and the geographic distribution of licensed businesses across the city.

### corrupt（注入错误，无校验）

This dataset contains 2,000 license applications filed with New York City, covering 35 columns that describe the applicant business, license category, application type, intake channel, submission and closing dates, and current status. Each record identifies a business by name and unique ID and classifies it by one of 40 business categories, such as Home Improvement Contractor or Sightseeing Guide. Many rows also include contact details and detailed location information, including address, borough, community board, census tract, and latitude and longitude, though these geographic fields are missing for roughly 40 percent of records. The data can support analysis of licensing trends, approval outcomes, and the geographic distribution of licensed businesses across the city.

### corrupt+cc（交叉校验）

This dataset contains 2,000 license applications filed with a New York City licensing agency, with 35 columns covering business identity, license category, application type, intake channel, status, and key dates such as submission and closure. Each record links a business or individual to a license number, business category, and application outcome, and most rows also include address details, borough, community board, census geography, and latitude and longitude for mapping. The data can be used to analyze licensing activity by category, location, and time, track approval and denial patterns, and study how applications move through the intake and review process.

---

## 47. [unit] 列 `eventid`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits between April and September 2026. Each record captures the event type, start and end times, entry date, and the streets where parking is held, along with the borough, community board, police precinct, and zip code. Permits are categorized by media type, such as television, film, theater, and commercial productions, with subcategories like episodic series and features. The data supports analysis of filming activity across New York City neighborhoods, including scheduling patterns, geographic concentration, and production types.

### corrupt（注入错误，无校验）

This dataset contains 2,000 film and television production permits issued by the Mayor's Office of Media & Entertainment, covering events from April to September 2026. Each record captures the event type, such as shooting or rigging permits, along with start and end times, entry date, and the streets where parking is held. Location details include borough, community board, police precinct, zip code, and country, while category and subcategory fields describe the production type, such as episodic series or feature films. The data can support analysis of filming activity across neighborhoods, permit scheduling, and the geographic distribution of media production in New York City.

### corrupt+cc（交叉校验）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits across New York City's five boroughs between April and September 2026. Each record captures event timing, location details including parking-held streets, community boards, police precincts, and zip codes, along with media categories such as television, film, and commercials. The data supports analysis of filming activity patterns, neighborhood impacts, and permit scheduling across the city.

---

## 48. [unit] 列 `fully_vaccinated`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, with each row identified by a school DBN code and no missing values in any of the six columns. It reports counts of students over five who are active and those with at least one dose, alongside the corresponding rates, plus counts and rates for fully vaccinated students. The rate columns range from 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with means near 0.57 and 0.49. The data can support comparisons of vaccination coverage across schools and districts, and help identify schools with lower uptake.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes that include borough and district information. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, along with the corresponding rates. The rate columns range from 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with average rates of about 0.57 and 0.49. The data can support comparisons of vaccination coverage between schools and help identify schools with lower uptake.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes that include borough and district information. Each row records the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, along with the corresponding rates. The counts and rates are education and healthcare measurements, with rates ranging from about 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination. The data can be used to compare vaccination coverage across schools and districts, identify schools with low uptake, and support public health outreach and education planning.

---

## 49. [unit] 列 `geo_join_id`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains air quality measurements for New York City, covering fine particles, nitrogen dioxide, and ozone across 2022 to 2024. Each row records a pollutant, measurement type such as annual, summer, or winter mean, the unit in parts per billion or micrograms per cubic meter, and a numeric value. Locations are described by geographic type, including community districts, United Hospital Fund neighborhoods, boroughs, and citywide, along with place names and join identifiers. The data can support comparisons of pollution levels across neighborhoods and years, tracking air quality trends, and identifying areas with higher exposure to harmful pollutants.

### corrupt（注入错误，无校验）

This dataset contains 2,000 air quality records tracking three pollutants—fine particles (PM 2.5), nitrogen dioxide (NO2), and ozone (O3)—across New York City neighborhoods from 2022 to 2024. Each row reports a measured concentration for a specific pollutant, measurement type (annual, summer, or winter mean), and geographic area, with values in parts per billion or micrograms per cubic meter. Locations are described at several geographic levels, including community districts, United Hospital Fund neighborhoods, boroughs, and citywide. The data can support comparisons of pollution levels across neighborhoods and years, identify areas with elevated concentrations, and inform environmental health research and policy.

### corrupt+cc（交叉校验）

This dataset contains air quality measurements for New York City neighborhoods, covering fine particles, nitrogen dioxide, and ozone across annual, summer, and winter averages. Each row records a pollutant indicator, its measurement unit, a geographic area such as a community district or borough, and a year from 2022 to 2024, along with the measured value. The data can be used to compare pollution levels across neighborhoods and over time, identify areas with higher exposure, and support environmental health research or public awareness efforts.

---

## 50. [unit] 列 `hectare_squirrel_number`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains 2,000 records of squirrel observations from the Squirrel Census, with 31 columns covering location, time, physical traits, and behavior. Each row represents one sighting, identified by a unique squirrel ID, with coordinates and hectare grid cells for spatial analysis. Temporal details include the date and whether the sighting occurred in the morning or afternoon. Observers recorded age, fur color, and whether squirrels were running, chasing, climbing, eating, or foraging, along with vocalizations and tail movements. Many text fields, such as color notes and other interactions, are sparsely filled. The data can support studies of urban squirrel behavior, habitat use, and activity patterns.

### corrupt（注入错误，无校验）

This dataset contains 2,000 squirrel census observations with 31 columns covering location, time, physical traits, and behavior. Each record includes precise coordinates and hectare grid cells, a unique squirrel identifier, and the date and shift of observation. Physical attributes such as age and fur color are recorded, along with whether squirrels were running, chasing, climbing, eating, or foraging, plus vocalizations and tail movements. Many fields, especially notes and specific locations, are sparsely filled. The data can support studies of urban squirrel behavior, habitat use, and activity patterns, and can be used to build maps or predictive models of squirrel sightings.

### corrupt+cc（交叉校验）

This dataset contains 2,000 records of squirrel observations from New York City's Central Park, with 31 columns covering location, date, shift, age, fur color, and behavior. Each squirrel has a unique identifier, and coordinates, hectare, and geocoded location support spatial analysis, while date and shift capture when sightings occurred. Observers recorded activities such as running, chasing, climbing, eating, and foraging, along with vocalizations and interactions. Many text fields, including color notes and specific location, are sparsely populated. The data can support wildlife monitoring, urban ecology studies, and analyses of squirrel behavior and habitat use across the park.

---

## 51. [unit] 列 `incidentcount`　—　count -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset covers FDNY response times, recording monthly incident counts and average response times across New York City. Each row combines a year and month with an incident classification, such as structural fires or medical emergencies, and an incident borough, including a citywide total. The data spans 48 months and seven incident classifications across six borough areas, with incident counts ranging from 2 to 47,700 and a mean of about 3,919. Average response time is stored as text in minutes and seconds. The dataset can be used to compare response times and incident volumes across boroughs, incident types, and time periods.

### corrupt（注入错误，无校验）

This dataset covers FDNY response times and contains 2,000 rows across five columns, with no missing values. Each row combines a month from 2009 onward with an incident classification, such as structural fires or medical emergencies, and an incident borough, including a citywide total. The incident count column records how many incidents occurred, while the average response time is stored as text in minutes and seconds. Because the data links time, location, incident type, and response performance, it can be used to compare response times across boroughs and incident categories, track trends over time, and identify where delays are most common.

### corrupt+cc（交叉校验）

This dataset covers FDNY response times, recording monthly figures for New York City from 2009 onward. Each row combines a year and month with an incident classification, such as structural fires, medical emergencies, or false alarms, and an incident borough, which may be a specific borough or citywide. The incident count gives the number of incidents in that category, while the average response time is stored as text in minutes and seconds. The data can be used to compare response times across incident types, boroughs, and time periods, and to track trends in emergency response performance.

---

## 52. [unit] 列 `ky_cd`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning December 28 to December 31, 2025, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. It also includes geographic coordinates and point geometry for mapping arrest locations. The data supports analysis of crime patterns by offense type, location, and demographics, and can be used for mapping, trend exploration, and law enforcement research.

### corrupt（注入错误，无校验）

This dataset contains NYPD arrest records covering the period from December 28 to December 31, 2025, with 2,000 rows and 19 columns. Each record captures details such as the arrest date, offense description, law code and category, borough, precinct, jurisdiction, and demographic information about the person arrested, including age group, sex, and race. Geographic coordinates and point geometry are also included, enabling spatial analysis. The data can support research on crime patterns, demographic disparities in arrests, and neighborhood-level trends, and it may be useful for law enforcement analysis, public policy studies, and urban safety reporting.

### corrupt+cc（交叉校验）

This dataset contains NYPD arrest records covering the period from December 28 to December 31, 2025, with 2,000 rows and 19 columns. Each record captures details about an arrest, including the offense description, law code and category, borough, precinct, jurisdiction, and the demographics of the arrested person such as age group, sex, and race. The data also includes precise geographic coordinates, enabling spatial analysis of arrests across New York City. The dataset can be used to study crime patterns, examine demographic distributions of arrests, and analyze geographic hotspots. It supports research and policy analysis by law enforcement agencies, researchers, and the public.

---

## 53. [unit] 列 `latitude`　—　degrees latitude -> kilograms

- 假信号 fake: `{'terms': ['kilograms?|\\bkg\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['coordinate_unit_mismatch']

### clean（无错误）

This dataset contains ICAP business certification records, with 681 rows and 16 columns spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details, along with the business address state and zip code. Geographic fields such as borough, council district, census tract, latitude, longitude, building and parcel identifiers, and neighborhood names support location-based analysis, though roughly 42 percent of these spatial fields are missing. The data can be used to map certified businesses across New York City neighborhoods, analyze certification trends over time, and support planning or outreach by district and community board.

### corrupt（注入错误，无校验）

This dataset contains ICAP business certification records, with 681 rows spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details, along with the business address state and zip code. Roughly 58 percent of records include detailed New York City location data such as borough, census block, coordinates, council district, building and parcel identifiers, census tract, and neighborhood tabulation area. The data can support analysis of certified businesses by location, time, and company, including mapping business activity across boroughs and districts and examining geographic and temporal patterns in certifications.

### corrupt+cc（交叉校验）

This dataset contains ICAP business certification records, with 681 rows spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details, alongside the company's business address state and zip code. Roughly 58 percent of records include detailed New York City location information such as borough, census block, coordinates, council district, building and parcel identifiers, census tract, and neighborhood tabulation area, making the data useful for mapping certified businesses and analyzing their geographic distribution. The dataset can support research on business certification activity, contractor participation, and neighborhood-level economic patterns across New York City.

---

## 54. [unit] 列 `license_number`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset lists 2,000 active For Hire Vehicle drivers, each identified by a unique license number and name. Every record shares the same driver type and wheelchair accessible vehicle training status, so these fields offer little variation. Expiration dates range from late 2026 to early 2030, which supports tracking when individual licenses remain valid. All records were updated on the same date and time, indicating a single snapshot of the registry. The data can be used to monitor driver credentials, identify upcoming license expirations, and analyze the active driver population for transportation planning and regulatory oversight.

### corrupt（注入错误，无校验）

This dataset lists active For Hire Vehicle drivers, with 2,000 rows and seven columns. Each record includes a license number, driver name, license type, expiration date, wheelchair accessibility training status, and the date and time the record was last updated. All drivers in this sample are classified as For Hire Vehicle Drivers and are marked as WAV trained, and every record was updated on the same date at 14:00. The license number serves as an identifier, while names support identification and expiration dates track license validity. This dataset can be used to monitor active driver licenses, verify accessibility training, and track record updates.

### corrupt+cc（交叉校验）

This dataset lists active For Hire Vehicle drivers, with each row representing one licensed driver identified by a unique license number. It includes the driver's name, license type, expiration date, and wheelchair accessible vehicle training status, along with the date and time the record was last updated. All drivers in this sample are classified as For Hire Vehicle Drivers and are marked as WAV trained, and the records share a single update timestamp. The data can support tracking driver license validity, monitoring certification status, and maintaining current driver records. It may also be useful for analyzing the active driver workforce and planning accessibility-related services.

---

## 55. [unit] 列 `longitude`　—　degrees longitude -> kilograms

- 假信号 fake: `{'terms': ['kilograms?|\\bkg\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['coordinate_unit_mismatch']

### clean（无错误）

This dataset contains 2,000 motor vehicle collision records from New York City, covering crashes between November 13 and November 21, 2026. Each record captures the date, time, borough, zip code, coordinates, and street names of the incident, along with counts of persons, pedestrians, cyclists, and motorists injured or killed. It also includes up to five contributing factors and vehicle types per collision, plus a unique collision identifier. Location fields support mapping and spatial analysis, while categorical fields enable classification of causes and vehicles. The data can be used to analyze crash patterns, identify high-risk locations and times, study contributing factors, and support traffic safety planning and policy decisions.

### corrupt（注入错误，无校验）

This dataset records motor vehicle collisions, with 2,000 rows and 29 columns covering crash date and time, borough, zip code, coordinates, street names, and detailed injury and fatality counts for persons, pedestrians, cyclists, and motorists. Each collision also includes contributing factors and vehicle types, plus a unique collision ID. The data spans November 13 to 21, 2026, and covers Brooklyn, Queens, Manhattan, the Bronx, and Staten Island. Some fields, such as zip code and secondary vehicle details, are often missing. The dataset supports traffic safety analysis, including identifying high-risk locations, common contributing factors, and injury patterns by time and place.

### corrupt+cc（交叉校验）

This dataset records motor vehicle collisions, with each row representing a crash identified by a unique collision ID and dated between November 13 and November 21, 2026. It captures when and where crashes occurred through date, time, borough, zip code, coordinates, and street names, alongside counts of persons, pedestrians, cyclists, and motorists injured or killed. Contributing factors and vehicle types are recorded for up to five vehicles per crash. The data supports traffic safety analysis, such as identifying high-risk locations, common crash causes, and injury patterns, and can inform planning and prevention efforts.

---

## 56. [unit] 列 `lot`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 records and 33 columns covering complaint details, building locations, and problem classifications. Each record includes a received date, problem and complaint identifiers, building and borough information, and a full address with post code, block, lot, and apartment. Complaints are categorized by unit type, space type, emergency level, major and minor category, and problem code, along with status dates and descriptions. Geographic fields such as latitude, longitude, council district, census tract, and neighborhood tabulation area support spatial analysis. The data can be used to study housing code violations, complaint patterns, response outcomes, and neighborhood-level housing conditions across the five boroughs.

### corrupt（注入错误，无校验）

This dataset contains Housing Code Complaints filed across New York City's five boroughs, with 2,000 records spanning 2004 to 2024. Each row captures a single complaint, including when it was received, the building and apartment involved, the problem category and code, and how and when the complaint was resolved. Location details range from street address and postal code to latitude, longitude, community board, council district, and census tract. The data can support analyses of complaint patterns by neighborhood, building, or problem type, response times, and housing condition trends over time.

### corrupt+cc（交叉校验）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 rows and 33 columns covering complaints received between 2004 and 2024. Each record captures a complaint's timing, location, and classification, including borough, address, community board, census tract, and coordinates, along with problem categories, emergency type, and status descriptions. The data supports analyses of housing conditions, complaint patterns, and inspection outcomes across neighborhoods. It can be used to identify recurring building problems, compare complaint volumes by area, and study how emergency and non-emergency issues are resolved over time.

---

## 57. [unit] 列 `of_students_over_five_active`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row records the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding vaccination rates. The data includes both counts and rates, with rates averaging about 0.55 for at least one dose and 0.46 for full vaccination. Because it combines school identifiers with healthcare measures, the dataset can support analyses of vaccination coverage across schools and districts, comparisons between schools, and identification of gaps in student immunization.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, along with the corresponding rates. The data is complete, with no missing values, and rates range from about 0.12 to 0.94 for at least one dose and 0.10 to 0.93 for full vaccination. The school identifier supports district-level analysis, while the count and rate fields serve as education and healthcare measurements. The dataset can be used to compare vaccination coverage across schools and districts, identify schools with low uptake, and support public health and education planning.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school_dbn, with no missing values in any of the six columns. It reports counts of students over five who are active, students with at least one dose, and students fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The rate columns range from about 0.10 to 0.94, with mean full vaccination around 0.46. The data can support comparisons of vaccination coverage across schools and districts, tracking gaps between partial and full vaccination, and identifying schools with low uptake for public health outreach.

---

## 58. [unit] 列 `of_students_w_at_least_one`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The counts vary widely between schools, while the rate columns range from roughly 0.1 to 0.95. The data can be used to compare vaccination coverage across schools, identify schools with low uptake, and support public health or education planning around student immunization.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The data can be used to compare vaccination coverage across schools, spot schools with low uptake, and track progress toward full vaccination. Because the school identifier carries district-level spatial information, the data also supports geographic analysis of vaccination patterns.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row records the number of students over five who are active, the number with at least one vaccine dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The data includes counts and rates for healthcare-related vaccination measures and education-related enrollment counts. It can be used to compare vaccination coverage across schools, identify schools with low vaccination rates, and support public health monitoring and outreach efforts.

---

## 59. [unit] 列 `rnk`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset captures baby name trends across birth years, genders, and ethnic groups, with two thousand rows covering the years 2020 and 2021. Each record identifies a name along with its count and rank, where counts range from 10 to 446 and ranks span 1 to 91. The data includes four ethnic categories, with White Non Hispanic, Hispanic, Asian and Pacific Islander, and Black Non Hispanic represented. Birth year, gender, and ethnicity serve as aggregation keys, while name acts as an identifier and count and rank provide measurement and ranking information. This dataset can be used to analyze popular baby names, compare naming patterns across demographic groups, and track shifts in name popularity over time.

### corrupt（注入错误，无校验）

This dataset captures baby name trends across birth years 2020 and 2021, with 2,000 records organized by gender, ethnicity, and name. Each row reports how many babies received a given name within a demographic group, along with that name's rank, which averages about 48 and ranges from 1 to 91. The data covers four ethnic categories and both female and male genders, with no missing values. Birth year, gender, and ethnicity act as grouping keys, name serves as an identifier, and count and rank provide measurements. This dataset supports comparing name popularity across years, genders, and ethnic groups, and identifying the most common names.

### corrupt+cc（交叉校验）

This dataset captures baby name trends across birth years 2020 and 2021, with two thousand records covering gender, ethnicity, name, count, and rank. Each row reports how many babies received a given name within a gender and ethnic category, along with that name's popularity ranking. The data can be used to explore naming patterns over time, compare name popularity across gender and ethnic groups, and identify the most common names in each category. Birth year, gender, and ethnicity act as grouping keys, while name serves as an identifier and count and rank provide measurements for comparison.

---

## 60. [unit] 列 `salary`　—　US dollars -> percent

- 假信号 fake: `{'terms': ['%|\\bpercent(?:age)?s?\\b']}`

- 真信号 true: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['percent_out_of_bounds']

### clean（无错误）

This dataset covers Civil Service Certification and contains 2,000 records across 21 columns, each row describing a certification list entry for a named individual at a government agency. The data identifies people by first name, middle initial, and last name, and links them to agencies such as the Department of Transportation and the Department of Health and Mental Hygiene, along with job titles like Computer Systems Manager and Cyber Security Analyst. Numeric fields capture salary, the number certified, the number requested, and available vacancies, while date fields record request, certification, and expiration dates. Two columns, reissue date and selection certification description, are entirely empty. The dataset can support analysis of certification volumes, agency hiring needs, and salary levels across civil service job titles.

### corrupt（注入错误，无校验）

This dataset covers civil service certification records, with 2,000 rows and 21 columns describing certification lists issued by New York City agencies. Each row identifies a candidate by name and links them to an exam, a job title, an agency, and a certification sequence number used for ranking. The data includes request, certification, and expiration dates, along with salary, the number of people certified, the number requested, and the number of vacancies. Most records involve the Department of Transportation and titles such as Computer Systems Manager and Cyber Security Analyst. The dataset can support analysis of hiring demand, certification volumes, and agency staffing needs.

### corrupt+cc（交叉校验）

This dataset covers Civil Service Certification and contains 2,000 rows and 21 columns, with each row representing a certification list entry tied to an exam, a job title, and a hiring agency. It records candidate names, agency and title descriptions, request and certification dates, expiration dates, salaries, and counts of certified candidates, requested candidates, and vacancies. The data supports analysis of certification activity across agencies such as the Department of Transportation and the Department of Health and Mental Hygiene, including comparisons of salaries, list sizes, and vacancy counts by job title. Two columns, reissue date and selection certification description, are entirely empty.

---

## 61. [unit] 列 `total_adults_in_shelter`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single adults, and families with children, along with breakdowns by gender and family type. The date field serves as an aggregation key, while the remaining columns are demographic measurements. The data can support analyses of shelter population trends over time, comparisons across household types, and planning or research related to homelessness services.

### corrupt（注入错误，无校验）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single adults, and families with children, along with breakdowns by gender and family type. The date field serves as an aggregation key, while the remaining columns are demographic measurements. Researchers and policymakers can use this data to track trends in shelter occupancy over time, compare the composition of sheltered populations, and support planning and resource allocation for homelessness services.

### corrupt+cc（交叉校验）

This dataset provides a daily shelter census covering the period from March 2021 to August 2026, with 2,000 records and 13 columns. Each row records the date of the census along with counts of adults, children, and total individuals in shelter, broken down by single adults and families with children. The data also distinguishes single adult men and women, families with children, and adult families. Because the date field serves as an aggregation key and all other fields are demographic measurements, the dataset supports tracking shelter population trends over time, comparing household types, and analyzing demand for shelter services.

---

## 62. [unit] 列 `us_congress`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, borough, and park classification, along with identifiers and administrative details such as community board, council district, and jurisdiction. The data also provides geographic context through police precinct, political districts, ZIP code, and a multipolygon geometry field, making it suitable for mapping and spatial analysis. Acquisition dates span from 1686 to 2025, and parcel sizes range from very small strips to large parks. The dataset can support research on parkland ownership, land acquisition trends, and park distribution across New York City.

### corrupt（注入错误，无校验）

This dataset contains records about NYC Parks properties, with 2,000 rows and 33 columns covering details such as acquisition dates, acreage, addresses, borough, park names, and park categories. Each record includes geographic identifiers like community board, council district, police precinct, and ZIP code, along with a multipolygon geometry field that maps the property's boundaries. Acquisition dates span from 1686 to 2025, and parcel sizes range from very small strips to large parks over 2,700 acres. The data can support park inventory analysis, land acquisition research, mapping of park access by neighborhood, and planning decisions about open space across the five boroughs.

### corrupt+cc（交叉校验）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, location, and a mapped multipolygon geometry, along with administrative details such as borough, community board, council district, and police precinct. Categorical fields classify each site by type and subcategory, such as neighborhood park, garden, or playground, and flag attributes like waterfront status and permit eligibility. The data can support analyses of parkland distribution, acquisition trends over time, and geographic access to open space by district.

---

## 63. [unit] 列 `vehicle_license_number`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['money_without_cue']

### clean（无错误）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, license plate, VIN, vehicle year, and license type, along with the driver's name and expiration date. Base information such as base name, type, phone number, website, and address is also provided, plus dates for certification and hack-up. Many fields have missing values, including permit license number, wheelchair accessibility, and vehicle type. The data can support research on for-hire vehicle fleets, base operators, vehicle characteristics, and licensing status.

### corrupt（注入错误，无校验）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, driver name, license type, expiration date, DMV plate, VIN, vehicle year, and base information such as name, type, phone, website, and address. Many records also note wheelchair accessibility, certification and hack-up dates, and vehicle classification. Several fields are largely empty, including permit license number, certification date, hack-up date, and vehicle type. The data can support searches and analysis of licensed for-hire vehicles, their operators, and affiliated bases.

### corrupt+cc（交叉校验）

This dataset lists active for-hire vehicles, with each row describing a licensed vehicle, its driver or owner, and the base or company it operates under. It covers vehicle details such as license plate, VIN, model year, and wheelchair accessibility, along with license and permit numbers, expiration and certification dates, and base contact information including phone, website, and address. Most records are black cars, and the data is current as of a single update date. The dataset can be used to study the for-hire vehicle fleet, check licensing and expiration status, and find accessible vehicles or base contacts.

---

## 64. [unit] 列 `y_coord_cd`　—　None -> US dollars

- 假信号 fake: `{'terms': ['\\$|\\bdollars?\\b|\\busd\\b']}`

- 真信号 true: `{}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['coordinate_unit_mismatch', 'money_without_cue']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest details, offense descriptions, law categories, borough and precinct locations, and demographic information about arrested individuals. Each record includes precise geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data supports analyses of crime patterns by offense type, location, and demographics, and can be used by researchers, policymakers, and analysts to study arrest trends, allocate resources, and examine the geographic and demographic distribution of arrests over time.

### corrupt（注入错误，无校验）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. Each record also includes geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data can support analyses of crime patterns by offense type, location, and demographics, and may be useful for researchers, policymakers, and analysts studying law enforcement activity, resource allocation, and public safety trends.

### corrupt+cc（交叉校验）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. Each record also includes geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data can support analyses of crime patterns by offense type, location, and demographics, and may be useful for researchers, policymakers, and analysts studying law enforcement activity, resource allocation, and public safety trends.

---

## 65. [type] 列 `app_no`　—　integer -> epoch datetime 1970-03-10..1970-03-13

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [5922000.0, 6161000.0, 6156000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'sample_outside_date_range', 'samples_not_dates']

### clean（无错误）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and current statuses. Each record shows whether requirements such as drug tests, WAV courses, defensive driving, driver exams, and medical clearance forms are complete or still needed, along with any other outstanding items. The data supports monitoring of licensing workflows, identifying incomplete applications, and analyzing approval or denial patterns over time. Application dates span from 1997 to 2026, while the last update field reflects a single snapshot date of November 24, 2026.

### corrupt（注入错误，无校验）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types such as HDR, PDR, and VDR, application dates, and current status values including Incomplete, Approved - License Issued, Denied, Under Review, and Pending Fitness Interview. Each record also shows the completion state of requirements such as drug tests, WAV courses, defensive driving, driver exams, medical clearance forms, and other items like fingerprints or a DMV license copy. The data can support monitoring of licensing workflows, identifying common outstanding requirements, and analyzing approval or denial patterns over time.

### corrupt+cc（交叉校验）

This dataset tracks driver application status records, with 2,000 rows and 12 columns covering application identifiers, license types, application dates, and overall status outcomes such as incomplete, approved, denied, under review, or pending fitness interview. Each record also shows the completion state of individual requirements, including drug tests, WAV courses, defensive driving, driver exams, medical clearance forms, and other items like fingerprints or a DMV license copy. The data can support monitoring of application progress, identification of common outstanding requirements, and analysis of approval or denial patterns over time.

---

## 66. [type] 列 `bin`　—　integer -> epoch datetime 1970-01-12..1970-03-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [1000000.0, 5172000.0, 2702000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'sample_outside_date_range', 'samples_not_dates']

### clean（无错误）

This dataset contains ICAP business certification records, with 681 rows and 16 columns spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details, along with the business address state and zip code. Geographic fields such as borough, council district, census tract, latitude, longitude, building and parcel identifiers, and neighborhood names support location-based analysis, though roughly 42 percent of these spatial fields are missing. The data can be used to map certified businesses across New York City neighborhoods, analyze certification trends over time, and support planning or outreach by district and community board.

### corrupt（注入错误，无校验）

This dataset contains 681 records of ICAP business certifications, with dates spanning March 2023 to March 2026. Each row identifies a contracting company, its site address, and contact details, along with the business address state, which is most often New York, New Jersey, or Pennsylvania. Roughly 42 percent of records include detailed New York City location data such as borough, census block, latitude and longitude, council district, building and parcel identifiers, census tract, and neighborhood tabulation area, enabling geographic analysis. The data can support research on certified businesses, contractor activity, and spatial patterns of certification across neighborhoods and districts.

### corrupt+cc（交叉校验）

This dataset contains ICAP business certification records, with 681 rows spanning dates from March 2023 to March 2026. Each record identifies a contracting company, its site address, and contact details such as phone number and business state, alongside geographic fields including borough, zip code, latitude, longitude, council district, census tract, and neighborhood tabulation area. Roughly 42 percent of the location-specific fields are missing, while company and address information is complete. The data supports analyses of certified businesses by location, industry, and time, useful for economic development, urban planning, and tracking certification activity across New York City neighborhoods.

---

## 67. [type] 列 `cemsid`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [12440.0, 4792.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset describes Parks Permit Areas, with 2,000 rows and 18 columns covering designated areas within New York City parks. Each record captures an area's size in acres, its type such as playground, lawn, or sidewalk, and its name, along with administrative locations including borough, community board, council district, park district, precinct, and zip code. The multipolygon column provides the geographic boundary of each area. The data can be used to locate and map permit areas, compare area sizes and types across districts, and support planning, permitting, and park management decisions.

### corrupt（注入错误，无校验）

This dataset describes Parks Permit Areas, with 2,000 rows and 18 columns covering designated areas within parks such as playgrounds, lawns, dog runs, and sidewalks. Each record includes the area size in acres, area type, park and property names, and administrative locations like borough, community board, council district, and zip code. Geographic boundaries are provided as multipolygon coordinates, enabling mapping and spatial analysis. The data can support park planning, permit management, and analysis of recreation space distribution across districts. It is useful for identifying available permit areas, comparing area types by location, and supporting administrative or geographic research.

### corrupt+cc（交叉校验）

This dataset describes Parks Permit Areas, with 2,000 rows and 18 columns covering designated areas within New York City parks. Each record captures an area's size in acres, its type such as playground, lawn, or dog run, and its name, along with administrative locations including borough, community board, council district, park district, precinct, and zip code. The multipolygon column provides coordinate geometry for mapping each area. The data can support park planning, permit management, and geographic analysis, such as comparing area types across districts or mapping recreation spaces by neighborhood.

---

## 68. [type] 列 `cert_issue_no`　—　integer -> epoch datetime 1970-01-02..1970-01-02

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [92760.0, 92770.0, 92760.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'sample_outside_date_range', 'samples_not_dates']

### clean（无错误）

This dataset covers Civil Service Certification and contains 2,000 records across 21 columns, each row describing a certification list entry for a named individual at a government agency. The data identifies people by first name, middle initial, and last name, and links them to agencies such as the Department of Transportation and the Department of Health and Mental Hygiene, along with job titles like Computer Systems Manager and Cyber Security Analyst. Numeric fields capture salary, the number certified, the number requested, and available vacancies, while date fields record request, certification, and expiration dates. Two columns, reissue date and selection certification description, are entirely empty. The dataset can support analysis of certification volumes, agency hiring needs, and salary levels across civil service job titles.

### corrupt（注入错误，无校验）

This dataset covers civil service certification records, with 2,000 rows and 21 columns describing candidates, agencies, job titles, and certification details. Each row links a named candidate to an exam, a hiring agency such as the Department of Transportation or Health and Mental Hygiene, and a job title like Computer Systems Manager or Cyber Security Analyst. Numeric fields capture salary, the number certified, the number requested, and available vacancies, while date fields record request, certification, and expiration dates. Several columns are identifiers or aggregation keys, and two columns are entirely empty. The data can support analysis of certification volumes, agency hiring needs, salary levels, and certification timelines across civil service lists.

### corrupt+cc（交叉校验）

This dataset covers Civil Service Certification and contains 2,000 records with 21 columns describing certification lists issued by New York City agencies. Each row identifies a candidate by name and links them to an exam, a job title, an agency, and a certification sequence number used for ranking. The data includes request, certification, and expiration dates, along with salary, the number certified, the number requested, and the number of vacancies. Most records involve the Department of Transportation, Health and Mental Hygiene, or Finance, and titles such as Computer Systems Manager and Cyber Security Analyst. The reissue date and selection certification description fields are entirely empty. Researchers can use this dataset to study civil service hiring, certification volumes, and agency staffing needs.

---

## 69. [type] 列 `cnt`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [10.0, 446.0, 28.61]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset captures baby name trends across birth years, genders, and ethnic groups, with two thousand rows covering the years 2020 and 2021. Each record identifies a name along with its count and rank, where counts range from 10 to 446 and ranks span 1 to 91. The data includes four ethnic categories, with White Non Hispanic, Hispanic, Asian and Pacific Islander, and Black Non Hispanic represented. Birth year, gender, and ethnicity serve as aggregation keys, while name acts as an identifier and count and rank provide measurement and ranking information. This dataset can be used to analyze popular baby names, compare naming patterns across demographic groups, and track shifts in name popularity over time.

### corrupt（注入错误，无校验）

This dataset captures baby name trends across birth years 2020 and 2021, with 2,000 records covering six attributes: birth year, gender, ethnicity, name, count, and rank. Each row reports how many babies of a given gender and ethnicity received a particular name in a given year, along with that name's popularity rank. Names are identified individually, while gender, ethnicity, and birth year serve as grouping keys, and counts act as the measurement of frequency. With 1,128 unique names and ranks ranging from 1 to 91, the data supports analyses of naming popularity, demographic differences in name choice, and year-over-year shifts in baby name trends.

### corrupt+cc（交叉校验）

This dataset captures baby name trends across birth years 2020 and 2021, with two thousand records covering six attributes. Each row links a first name to a gender, an ethnicity category, a birth year, a count, and a rank, making it possible to compare how popular names differ by demographic group. The data supports analyses of naming popularity, shifts between years, and differences across gender and ethnic communities. Because names serve as identifiers while gender, ethnicity, and birth year act as grouping keys, the dataset suits demographic research, trend visualization, and exploratory comparisons of name frequency and ranking.

---

## 70. [type] 列 `community_board`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [101.0, 503.0, 295.5]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset contains 2,000 license applications filed with New York City, covering 35 columns that describe the applicant business, the license category, the application and closing dates, the current status, and the intake channel used. Each record identifies a business or individual by name and license number, classifies the request by business category, application type, and license type, and tracks its progress from submission to closure. Many rows also include detailed location information such as address, borough, community board, census tract, and coordinates, which supports geographic analysis. The data can be used to study licensing trends, approval outcomes, processing times, and the geographic distribution of licensed businesses across the city.

### corrupt（注入错误，无校验）

This dataset contains 2,000 license application records with 35 columns covering business identity, license category, application type, intake channel, status, and key dates such as submission and closure. It also includes detailed location information, including addresses, boroughs, community boards, census tracts, and coordinates, though some spatial fields are missing for about 40 percent of rows. The data supports analysis of licensing trends, approval outcomes, processing times, and geographic distribution of applications across business categories such as home improvement contractors, sightseeing guides, and tobacco retailers.

### corrupt+cc（交叉校验）

This dataset contains 2,000 license applications filed with a New York City licensing agency, with 35 columns covering business identity, license category, application type, intake channel, submission and closing dates, status, and contact details. Each record links a business or individual to a specific license application, such as a home improvement contractor, sightseeing guide, or stoop line stand, and includes geographic identifiers like borough, community board, census tract, and coordinates where available. The data can be used to analyze licensing trends, approval outcomes, processing times, and the geographic distribution of licensed businesses across the city.

---

## 71. [type] 列 `complaint_number`　—　integer -> epoch datetime 1970-01-12..1970-03-02

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [1001000.0, 5200000.0, 3199000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'sample_outside_date_range', 'samples_not_dates']

### clean（无错误）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, location details, complaint categories, and inspection and disposition outcomes. Each complaint has a unique number, and status is either closed or active. Location fields include house number, street, ZIP code, building identification number, community board, and special district, while dates track when complaints were entered, inspected, and resolved. The data can support analyses of complaint patterns by location, category, and response time, and can help identify trends in building-related issues across neighborhoods and administrative districts.

### corrupt（注入错误，无校验）

This dataset contains 2,000 records of DOB complaints, with 15 columns covering complaint identifiers, status, dates, addresses, and inspection outcomes. Each row represents a building-related complaint, including details such as the complaint number, whether it is closed or active, the date entered, the property address with house number, street, ZIP code, and building identification number, as well as the community board and special district. The data also includes complaint category, organizational unit, disposition date and code, and inspection date. Most complaints are closed, and the special district field is largely missing. This dataset can be used to analyze complaint patterns, response times, inspection outcomes, and geographic distribution of building complaints across communities.

### corrupt+cc（交叉校验）

This dataset contains 2,000 records of Department of Buildings complaints, with 15 columns covering complaint identifiers, status, addresses, and inspection and disposition details. Each complaint has a unique number, and status is either closed or active. Dates span from 1989 to 2026, and locations are described through house number, street, zip code, building identification number, community board, and special district. Complaint categories and disposition codes provide further detail, while unit indicates the responsible organizational office. The data can support analysis of complaint patterns, response times, and building conditions across neighborhoods, and can help track how complaints move from entry through inspection to final disposition.

---

## 72. [type] 列 `eventid`　—　integer -> epoch datetime 1970-01-11..1970-01-12

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [937700.0, 971400.0, 956300.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'sample_outside_date_range', 'samples_not_dates']

### clean（无错误）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits between April and September 2026. Each record captures the event type, start and end times, entry date, and the streets where parking is held, along with the borough, community board, police precinct, and zip code. Permits are categorized by media type, such as television, film, theater, and commercial productions, with subcategories like episodic series and features. The data supports analysis of filming activity across New York City neighborhoods, including scheduling patterns, geographic concentration, and production types.

### corrupt（注入错误，无校验）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits across New York City's five boroughs. Each record includes event identifiers, start and end times, entry dates, parking restrictions, and location details down to community board, police precinct, and zip code. The data also categorizes productions by media type, such as television, film, and commercials, and notes the country of origin. It can be used to analyze filming activity patterns, location clustering, and scheduling trends across neighborhoods and time periods.

### corrupt+cc（交叉校验）

This dataset contains 2,000 film permit records issued by the Mayor's Office of Media & Entertainment, covering events such as shooting, rigging, and theater load-in permits between April and September 2026. Each record includes event identifiers, start and end times, entry dates, and the streets where parking is held, along with location details like borough, community board, police precinct, and zip code. The data also categorizes productions by media type, such as television, film, and commercials. It can be used to analyze filming activity across New York City neighborhoods, examine permit timing and agency patterns, or study the geographic distribution of media production.

---

## 73. [type] 列 `hectare_squirrel_number`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [23.0, 4.194]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset contains 2,000 records of squirrel observations from the Squirrel Census, with 31 columns covering location, time, physical traits, and behavior. Each row represents one sighting, identified by a unique squirrel ID, with coordinates and hectare grid cells for spatial analysis. Temporal details include the date and whether the sighting occurred in the morning or afternoon. Observers recorded age, fur color, and whether squirrels were running, chasing, climbing, eating, or foraging, along with vocalizations and tail movements. Many text fields, such as color notes and other interactions, are sparsely filled. The data can support studies of urban squirrel behavior, habitat use, and activity patterns.

### corrupt（注入错误，无校验）

This dataset contains 2,000 squirrel census observations with 31 columns covering location, time, physical traits, and behavior. Each record includes precise coordinates and hectare grid cells, a date and AM or PM shift, and a unique squirrel identifier. Physical attributes include age, primary and highlight fur color, and color notes, while behavior is captured through boolean flags for running, chasing, climbing, eating, foraging, and vocalizations such as kuks, quaas, and moans, plus tail flags and twitches. Interaction fields record approaches, indifference, and running from. Many annotation fields are sparse, with color notes and other activities largely missing. The data can support studies of squirrel behavior, habitat use, and activity patterns across time and space.

### corrupt+cc（交叉校验）

This dataset contains 2,000 squirrel census observations with 31 columns covering location, time, physical traits, behavior, and interactions. Each record includes precise coordinates, a unique squirrel ID, hectare grid cell, date, and AM or PM shift, along with age and fur color attributes. Observers also logged activities such as running, chasing, climbing, eating, and foraging, plus vocalizations like kuks, quaas, and moans, and tail signals. Many text fields, including color notes and specific location, are sparsely filled. The data can support studies of urban squirrel behavior, habitat use, and activity patterns across space and time.

---

## 74. [type] 列 `incidentcount`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [2.0, 47700.0, 3919.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset covers FDNY response times, recording monthly incident counts and average response times across New York City. Each row combines a year and month with an incident classification, such as structural fires or medical emergencies, and an incident borough, including a citywide total. The data spans 48 months and seven incident classifications across six borough areas, with incident counts ranging from 2 to 47,700 and a mean of about 3,919. Average response time is stored as text in minutes and seconds. The dataset can be used to compare response times and incident volumes across boroughs, incident types, and time periods.

### corrupt（注入错误，无校验）

This dataset covers FDNY response times and contains 2,000 rows across five columns. Each record combines a month and year with an incident classification, an incident borough, an incident count, and an average response time. The data spans 48 months and seven incident classifications, including structural fires, medical emergencies, and false alarms, across six borough categories such as Citywide, Manhattan, and the Bronx. Incident counts serve as public safety measurements, while average response times are recorded at minute-level resolution. The dataset can be used to compare response times across incident types and boroughs, track trends over time, and identify areas where emergency response may need improvement.

### corrupt+cc（交叉校验）

This dataset covers FDNY response times, recording monthly incident counts and average response times across New York City. Each row combines a year and month with an incident classification, such as structural fires or medical emergencies, and an incident borough, ranging from individual boroughs to a citywide total. The data spans 48 months and seven incident classifications across six borough locations, with incident counts and average response times measured in minutes and seconds. Because the records are organized by month, classification, and borough, the dataset supports comparing response performance over time, across incident types, and between boroughs, making it useful for public safety analysis and trend monitoring.

---

## 75. [type] 列 `individuals_in_adult_families_in_shelter`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [2904.0, 6569.0, 4394.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single adults, and families with children, along with breakdowns by gender and family type. The date field serves as an aggregation key, while the remaining columns are demographic measurements. The data can support analyses of shelter population trends over time, comparisons across household types, and planning or research related to homelessness services.

### corrupt（注入错误，无校验）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row captures a daily snapshot of shelter populations, including totals for adults, children, single adults, and families with children, broken down further by gender and household type. The date field serves as the aggregation key, while the remaining columns are demographic measurements. The data can support analyses of homelessness trends over time, comparisons of single adults versus families, and planning of shelter capacity and services.

### corrupt+cc（交叉校验）

This dataset contains shelter census records collected on 2,000 distinct dates between March 2021 and August 2026, with no missing values in any of its thirteen columns. Each row reports counts of adults, children, single adult men and women, families with children, and adult families in shelter, along with combined totals. The date field serves as an aggregation key, while the remaining columns are demographic measurements. Researchers can use this data to track trends in shelter population composition over time, compare the share of single adults versus families with children, and support planning or policy analysis for homelessness services.

---

## 76. [type] 列 `license_number`　—　integer -> epoch datetime 1970-01-05..1970-03-13

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [349600.0, 6159000.0, 5495000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'sample_outside_date_range', 'samples_not_dates']

### clean（无错误）

This dataset lists 2,000 active For Hire Vehicle drivers, each identified by a unique license number and name. Every record shares the same driver type and wheelchair accessible vehicle training status, so these fields offer little variation. Expiration dates range from late 2026 to early 2030, which supports tracking when individual licenses remain valid. All records were updated on the same date and time, indicating a single snapshot of the registry. The data can be used to monitor driver credentials, identify upcoming license expirations, and analyze the active driver population for transportation planning and regulatory oversight.

### corrupt（注入错误，无校验）

This dataset lists active For Hire Vehicle drivers, with 2,000 records and seven columns. Each row identifies a driver by license number and name, along with the license type, expiration date, and wheelchair accessible vehicle training status. All records share the same type, WAV training status, and update timestamp, so the data reflects a single snapshot taken on November 24, 2026, at 14:00. The license numbers appear as dates in the data, which is a formatting quirk rather than meaningful dates. The dataset can be used to track driver license validity, monitor upcoming expirations, and analyze the active driver workforce.

### corrupt+cc（交叉校验）

This dataset lists 2,000 active For Hire Vehicle drivers, with each record identified by a unique license number and the driver's name. All drivers share the same type, For Hire Vehicle Driver, and all are marked as wheelchair accessible trained (WAV), so these fields are uniform across the data. Expiration dates range from November 2026 to January 2030, which helps track when each driver's credential is valid. The last date and time updated are identical for every row, showing a single snapshot taken on November 24, 2026, at 14:00. The dataset can be used to monitor driver credentials, check expiration timelines, and confirm wheelchair accessibility certification among active drivers.

---

## 77. [type] 列 `list_title_code`　—　integer -> epoch datetime 1970-01-01..1970-01-02

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [10000.0, 92520.0, 59290.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset contains civil service exam list records for 2,000 candidates, with each row representing a person's placement on a specific eligible list. It includes candidate names, adjusted final averages, job title codes and descriptions, agency information, and key dates such as publication, establishment, anniversary, and extension dates. Credit attributes for veterans, legacy, and residency are also captured, though most are sparsely populated. The data can be used to analyze civil service hiring lists, compare scores across job titles and agencies, track list timelines, and study how preference credits affect candidate rankings.

### corrupt（注入错误，无校验）

This dataset contains Civil Service List records covering 2,000 individuals across 20 columns, including exam numbers, list numbers, candidate names, adjusted final averages, job titles, agencies, and key dates such as establishment, anniversary, and extension dates. Each row represents a candidate's placement on a civil service eligibility list, with scores and optional credits for veterans, legacy, or residency. The data can be used to analyze hiring trends, compare exam outcomes across agencies and job titles, track list longevity, and study how preference credits affect candidate rankings in public-sector employment.

### corrupt+cc（交叉校验）

This dataset contains Civil Service List records for 2,000 individuals, capturing exam numbers, list numbers, names, adjusted final averages, job titles, and hiring agencies. Each row links a candidate to a civil service exam and title, with dates for publication, establishment, anniversary, and extension, plus credit attributes such as veteran, legacy, and residency credits. The data supports analyzing candidate rankings, exam outcomes, and agency hiring needs. Because many credit fields are sparsely populated and division codes are empty, users should account for missing values. It can help researchers and agencies study civil service recruitment, eligibility preferences, and workforce planning.

---

## 78. [type] 列 `lot`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [9080.0, 432.4]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 records and 33 columns covering complaint details, building locations, and problem classifications. Each record includes a received date, problem and complaint identifiers, building and borough information, and a full address with post code, block, lot, and apartment. Complaints are categorized by unit type, space type, emergency level, major and minor category, and problem code, along with status dates and descriptions. Geographic fields such as latitude, longitude, council district, census tract, and neighborhood tabulation area support spatial analysis. The data can be used to study housing code violations, complaint patterns, response outcomes, and neighborhood-level housing conditions across the five boroughs.

### corrupt（注入错误，无校验）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 rows and 33 columns covering complaints received between January 2004 and December 2024. Each record captures a complaint's timing, location, and classification, including borough, address, community board, census tract, and coordinates, along with categories such as major and minor problem types and emergency status. The data can support analyses of housing conditions, complaint patterns by neighborhood, and inspection outcomes. Most complaints are closed, and status descriptions explain the resolution, making the dataset useful for researchers, city agencies, and advocates studying housing quality and code enforcement.

### corrupt+cc（交叉校验）

This dataset contains Housing Code Complaints filed in New York City, with 2,000 rows and 33 columns covering complaint details, building locations, and problem classifications. Each record includes timestamps such as received date and status dates, geographic identifiers like borough, street address, community board, and coordinates, plus categorical fields describing the unit type, space type, and problem category. The data can be used to analyze housing code violations across neighborhoods, track complaint resolution times, identify common problems such as pests or water leaks, and support research on housing conditions and enforcement patterns by borough or district.

---

## 79. [type] 列 `number_of_pedestrians_injured`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [2.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset contains 2,000 motor vehicle collision records from New York City, covering crashes between November 13 and November 21, 2026. Each record captures the date, time, borough, zip code, coordinates, and street names of the incident, along with counts of persons, pedestrians, cyclists, and motorists injured or killed. It also includes up to five contributing factors and vehicle types per collision, plus a unique collision identifier. Location fields support mapping and spatial analysis, while categorical fields enable classification of causes and vehicles. The data can be used to analyze crash patterns, identify high-risk locations and times, study contributing factors, and support traffic safety planning and policy decisions.

### corrupt（注入错误，无校验）

This dataset contains 2,000 records of motor vehicle collisions, with 29 columns covering crash date and time, borough, zip code, coordinates, street names, injury and fatality counts, contributing factors, collision identifiers, and vehicle types. Crash dates span November 13 to 21, 2026. The data supports analysis of when and where collisions occur, which factors contribute to them, and how many people are injured or killed. Location fields allow mapping and borough-level comparison, while contributing factor and vehicle type fields support classification. The dataset can be used for traffic safety research, hotspot identification, and injury prevention planning.

### corrupt+cc（交叉校验）

This dataset records motor vehicle collisions, with 2,000 rows and 29 columns covering crash date and time, borough, zip code, coordinates, street names, and counts of persons, pedestrians, cyclists, and motorists injured or killed. It also captures contributing factors and vehicle types for up to five vehicles per collision. Crash dates span November 13 to 21, 2026, and boroughs include Brooklyn, Queens, Manhattan, Bronx, and Staten Island. The data supports analysis of collision patterns, injury severity, contributing causes, and vehicle involvement, and can help identify high-risk locations and times to inform traffic safety planning and prevention efforts.

---

## 80. [type] 列 `of_students_fully_vaccinated`　—　integer -> epoch datetime 1970-01-01..1970-01-06

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [9.0, 434600.0, 548.8]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The counts vary widely between schools, while the rate columns range from roughly 0.1 to 0.95. The data can be used to compare vaccination coverage across schools, identify schools with low uptake, and support public health or education planning around student immunization.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row records the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates. Vaccination rates range from about 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with average rates near 0.56 and 0.47 respectively. The data can support analyses of vaccination coverage across schools and districts, comparisons between schools, and identification of schools with low uptake.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, each identified by a school DBN code. It records the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The counts and rates show considerable variation between schools, with full vaccination rates ranging from about 0.105 to 0.932. The data can be used to compare vaccination coverage across schools, identify schools with low uptake, and support public health and education planning around student immunisation.

---

## 81. [type] 列 `of_students_w_at_least_one`　—　integer -> epoch datetime 1970-01-01..1970-01-06

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [15.0, 502700.0, 634.7]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, with each row identified by a school DBN code and no missing values in any of the six columns. It reports counts of students over five who are active and those with at least one dose, alongside the corresponding rates, plus counts and rates for fully vaccinated students. The rate columns range from 0.13 to 0.95 for at least one dose and 0.11 to 0.93 for full vaccination, with means near 0.57 and 0.49. The data can support comparisons of vaccination coverage across schools and districts, and help identify schools with lower uptake.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates. The rate columns range from about 0.11 to 0.95, with average rates near 0.57 for at least one dose and 0.49 for full vaccination. The data combines education and healthcare measures, linking school identifiers to counts and rates. It can be used to compare vaccination coverage across schools, identify schools with low uptake, and support public health outreach.

### corrupt+cc（交叉校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes that include borough and district information. Each row reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates. The counts range widely, from 51 to over 800,000 active students, while vaccination rates generally fall between 0.11 and 0.95, with average rates near 0.57 for at least one dose and 0.49 for full vaccination. The data can support comparisons of vaccination coverage across schools and districts, helping identify gaps and inform public health and education planning.

---

## 82. [type] 列 `of_students_w_at_least_one`　—　integer -> epoch datetime 1970-01-01..1970-01-06

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [12.0, 487600.0, 615.6]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. Each row records the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding vaccination rates. The data includes both counts and rates, with rates averaging about 0.55 for at least one dose and 0.46 for full vaccination. Because it combines school identifiers with healthcare measures, the dataset can support analyses of vaccination coverage across schools and districts, comparisons between schools, and identification of gaps in student immunization.

### corrupt（注入错误，无校验）

This dataset covers student vaccination rates across 1,584 schools, identified by school DBN codes. It records the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The rate columns average around 0.55 and 0.46 respectively, ranging from roughly 0.10 to 0.94. The dataset can be used to compare vaccination coverage across schools, identify schools with low uptake, and support public health and education planning around student immunization.

### corrupt+cc（交叉校验）

This dataset, focused on student vaccination rates, contains 1,584 rows and six columns describing New York City schools. Each row is identified by a school code (school_dbn) and reports the number of students over five who are active, the number with at least one dose, and the number fully vaccinated, alongside the corresponding rates for at least one dose and full vaccination. The counts and rates vary widely across schools, with full vaccination rates ranging from about 10 to 93 percent. The data can support comparisons of vaccination coverage across schools and districts, helping identify schools with lower uptake for targeted public health outreach.

---

## 83. [type] 列 `pd_cd`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [49.0, 969.0, 436.2]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning December 28 to December 31, 2025, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. It also includes geographic coordinates and point geometry for mapping arrest locations. The data supports analysis of crime patterns by offense type, location, and demographics, and can be used for mapping, trend exploration, and law enforcement research.

### corrupt（注入错误，无校验）

This dataset contains NYPD arrest records with 2,000 rows and 19 columns, covering arrests from December 28 to December 31, 2025. Each record includes an arrest key, date, offense and law codes, descriptions, borough, precinct, jurisdiction, and demographic details such as age group, sex, and race. Geographic coordinates and point locations support spatial analysis. The data can be used to examine arrest patterns by offense type, location, and demographics, and to explore trends across precincts and boroughs. It is useful for law enforcement research, public safety analysis, and geographic studies of crime in New York City.

### corrupt+cc（交叉校验）

This dataset contains 2,000 NYPD arrest records spanning December 28 to December 31, 2025, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. Each record also includes geographic coordinates and point geometry for mapping. The data can support analyses of arrest patterns by offense type, location, and demographics, and is useful for crime mapping, precinct-level comparisons, and studies of law enforcement activity across New York City.

---

## 84. [type] 列 `precinct`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [123.0, 70.12]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, borough, and park classification, along with identifiers and administrative details such as community board, council district, and jurisdiction. The data also provides geographic context through police precinct, political districts, ZIP code, and a multipolygon geometry field, making it suitable for mapping and spatial analysis. Acquisition dates span from 1686 to 2025, and parcel sizes range from very small strips to large parks. The dataset can support research on parkland ownership, land acquisition trends, and park distribution across New York City.

### corrupt（注入错误，无校验）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, borough, community board, council district, and park classification such as neighborhood park, garden, or playground. Location fields span street intersections, ZIP codes, and political districts, while a multipolygon column stores each property's boundary geometry. Acquisition dates range from 1686 to 2025, and parcel sizes range from 0.001 to 2,772 acres. The data can support mapping parkland, analyzing acquisition history and acreage by district, and identifying waterfront or jointly operated sites.

### corrupt+cc（交叉校验）

This dataset covers NYC Parks properties, with 2,000 rows and 33 columns describing parkland parcels across the five boroughs. Each record includes an acquisition date, acreage, address, location, and a mapped multipolygon geometry, along with administrative details such as community board, council district, police precinct, and congressional, assembly, and senate districts. Categorical fields classify each site by type and subcategory, such as neighborhood park, garden, or playground, and flag waterfront status and permit-related attributes. The data can support mapping and analysis of parkland distribution, land acquisition trends, and neighborhood access to open space.

---

## 85. [type] 列 `time_period`　—　integer -> epoch datetime 1970-01-01..1970-01-01

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [2022.0, 2024.0, 2023.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `True`

- 交叉校验：detected=True  rules=['samples_not_dates']

### clean（无错误）

This dataset contains air quality measurements for New York City, covering fine particles, nitrogen dioxide, and ozone across 2022 to 2024. Each row records a pollutant, measurement type such as annual, summer, or winter mean, the unit in parts per billion or micrograms per cubic meter, and a numeric value. Locations are described by geographic type, including community districts, United Hospital Fund neighborhoods, boroughs, and citywide, along with place names and join identifiers. The data can support comparisons of pollution levels across neighborhoods and years, tracking air quality trends, and identifying areas with higher exposure to harmful pollutants.

### corrupt（注入错误，无校验）

This air quality dataset contains 2,000 records describing concentrations of fine particles (PM 2.5), nitrogen dioxide (NO2), and ozone (O3) across New York City neighborhoods. Each row pairs a pollutant and measurement type, such as annual, summer, or winter mean, with a geographic area defined at citywide, borough, community district, or neighborhood level, and a year from 2022 to 2024. Values are reported in micrograms per cubic meter or parts per billion. The data can support comparisons of pollution levels across neighborhoods and over time, identification of areas with elevated exposure, and analyses linking air quality to public health or environmental policy questions.

### corrupt+cc（交叉校验）

This dataset contains 2,000 records of air quality measurements for New York City, covering three pollutants: fine particles (PM 2.5), nitrogen dioxide (NO2), and ozone (O3). Each record reports a summer, winter, or annual mean value in parts per billion or micrograms per cubic meter, along with the geographic area and year of measurement. Locations span community districts, United Hospital Fund neighborhoods, boroughs, and citywide totals, with data covering 2022 through 2024. The data can support comparisons of pollution levels across neighborhoods and over time, identify areas with elevated exposure, and inform air quality and public health planning.

---

## 86. [type] 列 `vehicle_license_number`　—　integer -> epoch datetime 1970-02-27..1970-03-13

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [5007000.0, 6160000.0, 5837000.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'samples_not_dates']

### clean（无错误）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, license plate, VIN, vehicle year, and license type, along with the driver's name and expiration date. Base information such as base name, type, phone number, website, and address is also provided, plus dates for certification and hack-up. Many fields have missing values, including permit license number, wheelchair accessibility, and vehicle type. The data can support research on for-hire vehicle fleets, base operators, vehicle characteristics, and licensing status.

### corrupt（注入错误，无校验）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering each vehicle's license details, plate and VIN numbers, vehicle year, and whether it is wheelchair accessible. It also records the affiliated base organization, including its name, type, phone number, website, and address, along with certification and hack-up dates. Most vehicles are black cars, livery, or luxury bases, and many records are missing permit numbers or accessibility details. The data can support research on vehicle fleets, licensing status, accessibility, and base operations, and help users find or compare for-hire vehicle services.

### corrupt+cc（交叉校验）

This dataset lists active for-hire vehicles, with 2,000 rows and 23 columns covering vehicle, driver, and base details. Each record includes a vehicle license number, driver name, license type, expiration date, DMV plate, VIN, vehicle year, and base information such as name, type, phone, website, and address. Several fields are often missing, including permit license number, wheelchair accessibility, certification and hack-up dates, and vehicle type. The data can support searches and analysis of licensed for-hire vehicles, their operators, and affiliated bases, and help identify vehicle characteristics, base contacts, and licensing timelines.

---

## 87. [type] 列 `y_coord_cd`　—　integer -> epoch datetime 1970-01-02..1970-01-04

- 假信号 fake: `{'years': [1970]}`

- 真信号 true: `{'numbers': [125800.0, 268500.0, 205700.0]}`

- 正则检测：corrupt 出现假信号? `False` · 出现真信号? `False`

- 交叉校验：detected=True  rules=['llm_not_temporal', 'sample_outside_date_range', 'samples_not_dates']

### clean（无错误）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest details, offense descriptions, law categories, borough and precinct locations, and demographic information about arrested individuals. Each record includes precise geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data supports analyses of crime patterns by offense type, location, and demographics, and can be used by researchers, policymakers, and analysts to study arrest trends, allocate resources, and examine the geographic and demographic distribution of arrests over time.

### corrupt（注入错误，无校验）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest details, offense descriptions, law codes, borough and precinct locations, and demographic information about arrested individuals. Each record includes a unique arrest key, the arrest date, offense and legal classifications, and the person's age group, sex, and race. Geographic fields such as latitude, longitude, and coordinates allow mapping of arrests across the city. The data can support analyses of crime patterns by offense type, location, and demographics, and may be useful for researchers, policymakers, and public safety analysts studying arrest trends in New York City.

### corrupt+cc（交叉校验）

This dataset contains 2,000 NYPD arrest records spanning January 1 to March 30, 2026, with 19 columns covering arrest identifiers, dates, offense codes and descriptions, law categories, borough and precinct locations, jurisdiction, and demographic details such as age group, sex, and race. Each record also includes geographic coordinates and a geocoded point, enabling spatial analysis of arrests across New York City. The data can support analyses of crime patterns by offense type, location, and demographics, and may be useful for researchers, policymakers, and analysts studying law enforcement activity and public safety trends.

---
