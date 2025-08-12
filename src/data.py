"""
Data Module for Gmail Automation System
Contains resume content, training examples, and personal branding data
"""

# =============================================================================
# RESUME CONTENT DATA
# =============================================================================
RESUME_CONTENT = {
    'BA': {
        'name': 'Business Analyst',
        'title': 'Business Analyst | Data/BI Analyst | Product Owner | Data Systems Strategist',
        'summary': """I'm a Business Analyst with a strong foundation in data engineering, focused on delivering insight-driven solutions that align teams, improve processes, and accelerate decision-making. I work closely with stakeholders from end users to executives—to define meaningful KPIs, automate reporting workflows, and implement self-service analytics that turn complexity into clarity. Comfortable operating across healthcare, SaaS, and academic environments, I take a hands-on, systems-oriented approach to solving problems and building scalable solutions. Skilled in SQL, Power BI, Snowflake, dbt, and workflow automation tools like Airflow and Alteryx, I don't just analyze data, I build the pipelines and platforms that make it accessible, reliable, and ready for action.""",
        'key_experience': [
            'Defined KPIs with stakeholders and operational teams to track digital asset completeness, metadata consistency, and faculty engagement',
            'Led requirements gathering, backlog grooming, and sprint planning for a modular analytics platform built on GCP and Snowflake',
            'Built Power BI dashboards and DBT models enabling self-service data access across 5+ departments',
            'Automated workflows using Airflow and Power Automate, saving 30% in manual effort',
            'Conducted stakeholder interviews across wellness, facilities, and IT to elicit metrics and define success criteria'
        ],
        'skills': ['SQL', 'Power BI', 'Tableau', 'Excel', 'Python', 'Airflow', 'Alteryx', 'Snowflake', 'dbt', 'GCP', 'AWS', 'Azure', 'JIRA', 'Confluence', 'Agile', 'Scrum'],
        'focus': 'Business intelligence, data analysis, process optimization, and strategic decision-making',
        'experience_years': '4+ years of experience in business analysis, data analysis, and process improvement'
    },
    
    'CE': {
        'name': 'Cloud Engineer',
        'title': 'Data Engineer | Enterprise Cloud Engineer | BI Analyst | Devops & Automation Engineer',
        'summary': """I'm a Cloud & Infrastructure Engineer with experience of designing, automating, and managing secure, scalable cloud environments across AWS, GCP, and Azure. Specialized in Infrastructure-as-Code (Terraform, CloudFormation), containerized deployments (Docker), and CI/CD automation (GitHub Actions, Azure DevOps). Skilled in building resilient cloud platforms for data engineering and analytics, leveraging services like Snowflake, Redshift, and Fabric. Proven ability to bridge DevOps and DataOps through ETL automation, orchestration tools like Airflow and Power Automate, and real-time data flow using Kafka and Cloud Functions. Adept at cloud governance, FinOps optimization, and cross-functional collaboration in compliance-driven environments.""",
        'key_experience': [
            'Architected scalable infrastructure on GCP and AWS using Terraform, automating compute, storage, and networking components',
            'Developed ETL pipelines using PySpark and Snowflake for research analytics; automated catalog ingestion with Airflow',
            'Implemented CI/CD pipelines with Docker and GCP Cloud Build for data and infrastructure deployments',
            'Migrated on-prem analytics workloads to AWS using Lambda, S3, and RDS with secure IAM-based access control',
            'Built reusable Terraform modules for provisioning Azure VMs, storage, and networking components'
        ],
        'skills': ['AWS', 'GCP', 'Azure', 'Terraform', 'Docker', 'Kubernetes', 'CI/CD', 'GitHub Actions', 'Azure DevOps', 'IAM', 'CloudFormation', 'FinOps', 'Monitoring', 'Security'],
        'focus': 'Cloud architecture, infrastructure automation, and scalable deployments',
        'experience_years': '4+ years of experience in cloud infrastructure and DevOps practices'
    },
    
    'DE': {
        'name': 'Data Engineer',
        'title': 'Data Engineer | Data Analyst | BI Analyst | Full Stack Software Engineer',
        'summary': """I'm a Data & Automation Engineer with experience building scalable data platforms, real-time pipelines, and self-service analytics across AWS, GCP, and Microsoft Fabric. Skilled in Python, SQL, PySpark, Airflow, Kafka, and Snowflake, with strong focus on automation using Alteryx and Power Automate. I've delivered end-to-end solutions—from ingestion and transformation to Power BI and Tableau dashboards—while deploying robust CI/CD workflows with Docker, Terraform, and Git. Backed by certifications from Azure, GCP, Databricks, and IBM.""",
        'key_experience': [
            'Architected a modular data platform for analyzing archival catalogs using Snowflake and PySpark on GCP',
            'Automated the ingestion of digitized catalog entries and integrated third-party literary APIs using Airflow',
            'Built dbt-style transformation layers to curate and aggregate complex datasets on poet biographies and themes',
            'Implemented Kafka-based streaming to track real-time system updates, processing over 50M events',
            'Containerized data processing services with Docker and deployed robust CI/CD pipelines using GCP Cloud Build'
        ],
        'skills': ['Python', 'SQL', 'Airflow', 'Kafka', 'Snowflake', 'PySpark', 'dbt', 'AWS', 'GCP', 'Azure', 'Docker', 'Terraform', 'Power BI', 'Tableau', 'Alteryx'],
        'focus': 'Data infrastructure, ETL pipelines, cloud platforms, and automation',
        'experience_years': '4+ years of experience building scalable data pipelines and cloud-native systems'
    },
    
    'DBI': {
        'name': 'Data/BI Analyst',
        'title': 'Data Analyst | BI Analyst | Full Stack Software Engineer | Data Engineer',
        'summary': """I'm a Data analyst passionate about uncovering insights that drive business decisions, using tools like SQL, Python, Power BI, Tableau, and Snowflake. I've worked across AWS, GCP, and Microsoft Fabric—building dashboards, automating reports, and developing models to improve operations, forecasting, and engagement. I enjoy simplifying complex data through storytelling, whether by designing KPIs, running A/B tests, or partnering with stakeholders to answer critical business questions. Recently, I've focused on Microsoft Fabric—using OneLake, Data Factory Gen2, and Power BI to deliver enterprise-wide visibility. My work is backed by certifications from Azure, Databricks, GCP, IBM, and Power BI.""",
        'key_experience': [
            'Built executive dashboards in Power BI and Tableau that helped department heads monitor KPIs and drive strategic planning',
            'Developed Python-based forecasting models to predict claims and customer service loads, improving planning accuracy by 20%',
            'Ran A/B tests on outreach strategies, leading to a 12% boost in policy renewal engagement',
            'Automated weekly financial reporting with Airflow and Snowflake, saving nearly 20 hours of manual work per month',
            'Integrated ticketing, sensor, and web data into Snowflake dashboards, giving leadership a unified view'
        ],
        'skills': ['SQL', 'Python', 'Power BI', 'Tableau', 'Snowflake', 'AWS', 'GCP', 'Azure', 'Excel', 'Data Visualization', 'Analytics', 'Reporting', 'A/B Testing'],
        'focus': 'Data analysis, business intelligence, reporting, and data-driven insights',
        'experience_years': '4+ years of experience in data analysis and business intelligence'
    },
    
    'FS': {
        'name': 'Full Stack Software Engineer',
        'title': 'Full Stack Software Engineer | Data Engineer | Cloud Engineer',
        'summary': """I'm a Full Stack Software Engineer with 4+ years of experience building scalable web applications and cloud-native systems. Skilled in React, Next.js, Django, Node.js, Python, TypeScript, and PostgreSQL, with expertise in deploying applications across AWS, GCP, and Azure. I've delivered end-to-end solutions—from frontend user interfaces to backend APIs and database design—while implementing robust CI/CD workflows with Docker, Terraform, and Git. My experience spans both early-stage startups and enterprise environments, with a focus on creating performant, maintainable, and user-centric applications.""",
        'key_experience': [
            'Built scalable web applications using React, Next.js, Django, and Node.js across cloud platforms',
            'Developed RESTful APIs and microservices architecture for high-traffic applications',
            'Implemented CI/CD pipelines with Docker and cloud-native deployment strategies',
            'Designed and optimized database schemas using PostgreSQL, MySQL, and NoSQL databases',
            'Created responsive user interfaces and improved user experience through modern frontend frameworks'
        ],
        'skills': ['React', 'Next.js', 'Django', 'Node.js', 'Python', 'TypeScript', 'PostgreSQL', 'AWS', 'GCP', 'Azure', 'Docker', 'Git', 'REST APIs', 'GraphQL'],
        'focus': 'Full-stack development, web applications, cloud deployment, and user experience',
        'experience_years': '4+ years of experience building scalable web applications and cloud-native systems'
    }
}

# =============================================================================
# PERSONAL BRANDING AND CONTACT INFORMATION
# =============================================================================
CONTACT_INFO = {
    'name': 'Akshith Goud Mothkuri',
    'email': 'akshithmothkuri@gmail.com',
    'phone': '+1 (608) 217 6632',
    'location': 'Fitchburg, WI',
    'portfolio': 'akshithmothkuri.com',
    'linkedin': 'LinkedIn',
    'github': 'GitHub'
}

# =============================================================================
# EDUCATION INFORMATION
# =============================================================================
EDUCATION = {
    'masters': {
        'degree': 'Master of Science in Information (Data Track)',
        'school': 'University of Wisconsin, Madison',
        'period': 'September 2023 - May 2025',
        'gpa': '3.8 / 4.0 GPA'
    },
    'bachelors': {
        'degree': 'Bachelor of Technology in Computer Science Engineering',
        'school': 'Hindustan Institute of Technology and Science',
        'period': 'July 2019 - May 2023',
        'gpa': '3.4 / 4.0 GPA'
    }
}

# =============================================================================
# CERTIFICATIONS
# =============================================================================
CERTIFICATIONS = [
    'Microsoft Azure Fundamentals',
    'Databricks Data Engineer Associate',
    'SQL for Data Analysis',
    'Microsoft Azure Data Engineer Associate',
    'Power BI (PL-300)',
    'GCP Data Engineer',
    'IBM Data Analyst Professional Certificate'
]

# =============================================================================
# EMAIL TRAINING EXAMPLES
# =============================================================================
EMAIL_EXAMPLES = {
    'tech_startup': [
        {
            'subject': 'Engineering Role Interest — Cloud & Data Platforms',
            'company': 'Changepond',
            'resume_type': 'DE',
            'body': """Hi Changepond Team,

I'm reaching out to express interest in opportunities within your engineering team. I've been following Changepond's work in digital transformation and cloud-native solutions, and I'm excited about the chance to contribute to projects that blend scalable architecture with real-world impact—especially across healthcare, analytics, and enterprise platforms.

With 4+ years of experience in software and data engineering, I've built robust systems across cloud (AWS, GCP, Azure), data (Airflow, Kafka, Snowflake), and application layers (React, Django, Next.js). At the University of Wisconsin, I led development of AI-integrated research tools and scalable data pipelines, including CI/CD-ready microservices on GCP and real-time dashboards using Power BI and Azure Fabric.

I've also worked across early teams at startups in India and the U.S., contributing to projects similar to those at Changepond—like secure healthcare dashboards, cloud-native workflow platforms, and AI-assisted analytics systems. My stack spans Python, TypeScript, Go, SQL, React, GraphQL, and Terraform, with a strong focus on performance, maintainability, and client value.

If there's an opportunity to bring this blend of application development, cloud automation, and data infrastructure experience to your team, I'd love to connect. You'll find my resume and portfolio at akshithmothkuri.com, and I'd be happy to share more.

If you're open to a quick call, chat, or even just a short brainstorming session—just reply yes and I'll take care of the rest.

Warm regards,
Akshith Goud Mothkuri
akshithmothkuri@gmail.com | +1 (608) 217 6632
LinkedIn | GitHub"""
        }
    ],
    
    'consulting': [
        {
            'subject': 'Interested in Contributing to Acumium\'s Engineering Team',
            'company': 'Acumium',
            'resume_type': 'FS',
            'body': """Hi Acumium Team,

Really loved what you're building at Acumium and wanted to reach out to see if there are any openings for engineers to join your growing team. I've spent the last few years helping small and mid-sized businesses scale their digital presence—something I see at the heart of Acumium's work.

I have 4+ years of experience contributing to both early-stage startups and growing digital service firms, where I've delivered end-to-end solutions for clients ranging from local businesses to research institutions. I've made small to large-scale contributions at companies like Buildable, Hibu, and Brew City Marketing, supporting everything from frontend component development to backend service design and cloud deployments.

Across these projects, I've worked with React, Next.js, Django, GraphQL, PostgreSQL, and Node.js on the application layer—while using AWS, Azure, and GCP for scalable cloud hosting and CI/CD. I've also integrated Power BI and Google Analytics for data visibility, and Stripe for payment automation. At the University of Wisconsin, I led the development of intelligent research platforms, containerized microservices, and analytics dashboards—all built with clean UX and performance in mind.

If there's room for someone who can work across the stack and deliver client-centered platforms with speed and care, I'd love to connect. My resume and portfolio are at akshithmothkuri.com, and if you're open to a quick chat or brainstorming session, just reply yes and I'll handle the rest.

Warm regards,
Akshith Goud Mothkuri
akshithmothkuri@gmail.com | +1 (608) 217 6632
LinkedIn | GitHub"""
        }
    ],
    
    'enterprise': [
        {
            'subject': 'Application for Data Engineer Role — Experienced in Scalable Data Infrastructure',
            'company': 'Generic Enterprise',
            'resume_type': 'DE',
            'body': """Hi [Hiring Team],

I'm excited to apply for the Data Engineer position at your company. With over 4 years of experience designing and maintaining scalable data pipelines and cloud-native systems, I believe my background aligns well with the role's focus on building robust ETL workflows and supporting research-driven analytics.

At the University of Wisconsin and in previous roles, I architected and optimized data ingestion pipelines using Python and SQL, processed both financial and alternative datasets, and built APIs to expose clean data for real-time applications. My experience spans AWS cloud infrastructure with infrastructure-as-code practices (Terraform, Cloud Build), containerization using Docker, and CI/CD workflows to ensure smooth deployments and operational reliability.

Some highlights relevant to your needs:

• Developed automated ETL pipelines using Airflow and Python for large, irregular datasets, ensuring data quality and reliability.
• Worked with both SQL (PostgreSQL, Snowflake) and NoSQL databases (MongoDB), optimizing query performance and data integrity.
• Designed and deployed cloud-based services with monitoring and cost-efficient architecture on GCP and AWS.
• Integrated data governance and validation steps to maintain high accuracy across data workflows.

I am currently on OPT EAD status and eligible for STEM OPT extension. I am confident in my ability to manage my own sponsorship in the future and would not be a burden to your team or processes.

I've attached my resume and you can view my portfolio at akshithmothkuri.com. If you're open to a quick call or chat, just reply yes and I can set up a meeting that works best for you.

Thank you for considering my application. I look forward to the possibility of contributing to your team.

Best regards,
Akshith Goud Mothkuri
akshithmothkuri@gmail.com | +1 (608) 217 6632
Fitchburg, WI | akshithmothkuri.com"""
        }
    ],
    
    'local_business': [
        {
            'subject': 'Local Badger & Engineer in Fitchburg — Inspired by Coach Catalyst',
            'company': 'Coach Catalyst',
            'resume_type': 'DE',
            'body': """Hi Kane,

I recently came across Coach Catalyst while browsing businesses near me here in Fitchburg—and your company immediately stood out. As someone who studied and built tech in Wisconsin, I couldn't help but feel that familiar Badger pride when I saw what a lean, focused team like yours has accomplished. After digging into the platform and reading more about your journey, I was genuinely impressed by how thoughtfully you've scaled both the tech and the community.

Your approach to coach-client engagement is not only intuitive, but also clearly crafted by people who understand habit building, human behavior, and the operational pain points that most coaching platforms overlook. From the branding to the UX to your content and outreach—I think you're doing something special.

I'm a data engineer and full stack developer based here in Fitchburg with 4+ years of experience building and scaling tools across cloud platforms like AWS, GCP, and Azure. My background spans building AI-augmented dashboards, automating data-driven campaign strategies, designing CRM-style tools for coaching and behavior tracking, and supporting lean marketing and sales teams with smart automation.

That's why I wanted to reach out and ask—do you currently have any need for data or full stack support in your engineering or marketing workflows? If not, no worries at all. I'd still love to hear more about how you're envisioning the future of Coach Catalyst, and what you think has been the key to your team's success so far.

You can check out some of my work at akshithmothkuri.com, which I designed and built using AI-enhanced tools and my own React-based infrastructure. My resume is also attached for context.

If you're open to a quick call or chat, just reply yes—and I can set up a meeting that works best for you.

Warm regards,
Akshith Goud Mothkuri
akshithmothkuri@gmail.com | +1 (608) 217 6632
Fitchburg, WI — akshithmothkuri.com"""
        }
    ],
    
    'automotive': [
        {
            'subject': 'Love what you\'re building at Zimbrick',
            'company': 'Zimbrick Mercedes-Benz',
            'resume_type': 'DE',
            'body': """Hi [First Name],

I've been following what Zimbrick European is doing, and honestly, I'm really impressed. I don't have many hobbies outside building things with data and code, and I'm not great at small talk, but I am good at making systems work better. At this point, I just want to be part of something that's growing.

Really loved the customer experience you've built at Zimbrick and wanted to reach out to see if there were any openings or projects where I could help out. I have about 4 years of experience building full-stack applications, data pipelines, and automation systems at various companies where I helped scale operations and improve workflows.

Whether it's revamping your website, setting up better data tracking, automating repetitive tasks with smart AI integration, or just helping boost sales through predictive analytics—I'm genuinely excited about the automotive space and would love to contribute to what you're building. I've been working a lot with AI tools lately to make boring tasks disappear and help teams focus on what actually matters.

Being part of teams that move fast, one of my strongest suits has been jumping in wherever needed—from building customer-facing tools to backend systems to data analysis. I've worked across the entire stack and love the challenge of making complex things simple.

You can check out some of my work at akshithmothkuri.com - it shows how I blend engineering and smart automation to solve real problems.

I'd love to be part of the team at Zimbrick and help define where things go next. Looking forward to hearing from you!

Best,
Akshith

P.S. - If you're open to a quick call or chat, just reply yes, and I can set up a meeting that works for you."""
        }
    ]
}

# =============================================================================
# COMPANY RESEARCH PATTERNS
# =============================================================================
COMPANY_RESEARCH_PATTERNS = {
    'tech_startup': {
        'keywords': ['startup', 'scale', 'growth', 'innovation', 'disruption', 'funding', 'series'],
        'focus_areas': ['product development', 'user experience', 'scalability', 'market fit'],
        'tone': 'enthusiastic, forward-thinking, growth-oriented'
    },
    'consulting': {
        'keywords': ['consulting', 'client', 'service', 'solution', 'delivery', 'project'],
        'focus_areas': ['client relationships', 'project delivery', 'problem-solving', 'expertise'],
        'tone': 'professional, solution-oriented, client-focused'
    },
    'enterprise': {
        'keywords': ['enterprise', 'large-scale', 'infrastructure', 'compliance', 'security', 'reliability'],
        'focus_areas': ['scalability', 'reliability', 'compliance', 'enterprise-grade'],
        'tone': 'formal, professional, enterprise-focused'
    },
    'local_business': {
        'keywords': ['local', 'community', 'regional', 'small business', 'family-owned'],
        'focus_areas': ['community impact', 'local market', 'personal touch', 'growth'],
        'tone': 'personal, community-oriented, friendly'
    },
    'automotive': {
        'keywords': ['automotive', 'dealership', 'sales', 'customer experience', 'service'],
        'focus_areas': ['customer experience', 'sales process', 'service quality', 'digital transformation'],
        'tone': 'enthusiastic, customer-focused, industry-specific'
    }
}

# =============================================================================
# EMAIL STRUCTURE TEMPLATES
# =============================================================================
EMAIL_STRUCTURES = {
    'standard': {
        'opening': 'Express interest and mention company research',
        'background': 'Share relevant experience and skills',
        'connection': 'Connect experience to company needs',
        'portfolio': 'Mention portfolio and resume',
        'closing': 'Request meeting and provide contact info'
    },
    'conversational': {
        'opening': 'Casual, personal connection to company',
        'background': 'Share experience in relatable terms',
        'connection': 'Show understanding of company challenges',
        'portfolio': 'Mention work examples',
        'closing': 'Friendly call to action'
    },
    'formal': {
        'opening': 'Professional application approach',
        'background': 'Detailed experience and qualifications',
        'connection': 'Specific alignment with role requirements',
        'portfolio': 'Professional portfolio and resume mention',
        'closing': 'Formal closing and contact information'
    }
}

# =============================================================================
# PERSONAL BRANDING ELEMENTS
# =============================================================================
PERSONAL_BRANDING = {
    'name': 'Akshith Goud Mothkuri',
    'email': 'akshithmothkuri@gmail.com',
    'phone': '+1 (608) 217 6632',
    'location': 'Fitchburg, WI',
    'portfolio': 'akshithmothkuri.com',
    'linkedin': 'LinkedIn',
    'github': 'GitHub',
    'signature_style': 'professional yet approachable',
    'key_messages': [
        '4+ years of experience',
        'Full-stack and data engineering',
        'Cloud-native development',
        'AI and automation focus',
        'Scalable solutions',
        'Problem-solving approach'
    ]
} 