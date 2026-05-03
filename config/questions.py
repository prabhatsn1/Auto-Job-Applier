


###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
default_resume_path = "all resumes/default/resume.pdf"      # (In Development)

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience?
years_of_experience = "3"          # A number in quotes Eg: "0","1","2","3","4", etc.

# Use AI to answer unknown questions that don't have predefined answers
# When enabled, AI will intelligently answer questions using job description and your profile information
# When disabled, unknown questions will be answered randomly
use_ai_for_unknown_questions = True  # True or False - Set to False if you want to disable AI for unknown questions

# Do you need visa sponsorship now or in future?
require_visa = "No"               # "Yes" or "No"

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = "https://portfolio-psoni.vercel.app"             # "www.example.bio" or "" and so on....

# Please provide the link to your LinkedIn profile.
linkedIn = "https://www.linkedin.com/in/prabhatsn3"        # "https://www.linkedin.com/in/example" or "" and so on...

# What is the status of your citizenship? # If left empty as "", tool will not answer the question. However, note that some companies make it compulsory to be answered
# Valid options are: "U.S. Citizen/Permanent Resident", "Non-citizen allowed to work for any employer", "Non-citizen allowed to work for current employer", "Non-citizen seeking work authorization", "Canadian Citizen/Permanent Resident" or "Other"
us_citizenship = "Other"



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = 2500000          # Update this if you want a different expected salary/CTC.
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = 1700000            # Update this if you want a different current CTC.
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = 60                   # Any number >= 0 without quotes. Eg: 0, 7, 15, 30, 45, etc.
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = "Senior Software Engineer | Full Stack Developer | React, TypeScript, Python, Azure" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
Results-driven Senior Software Engineer with experience in full-stack development, cloud computing, and DevOps.
I build scalable web applications using React, TypeScript, Python, SQL, and Azure, and I enjoy collaborating across engineering and QA teams to deliver reliable, high-performance solutions.
"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
Dear Hiring Team,

I am a Senior Software Engineer with hands-on experience building scalable full-stack applications using React, TypeScript, Python, SQL, and Azure. In my current role at Optum Global Solution, I have worked closely with development and QA teams to deliver high-performance solutions and modernized legacy codebases by migrating them to React for better scalability, maintainability, and user experience.

I also bring practical project experience across web and mobile development, including applications built with Next.js, React Native, Azure, MongoDB, Clerk, and OpenAI integrations. I would welcome the opportunity to contribute this mix of product-focused engineering, collaboration, and problem-solving to your team.

Thank you for your time and consideration.
"""
##> ------ Dheeraj Deshwal : dheeraj9811 Email:dheeraj20194@iiitd.ac.in/dheerajdeshwal9811@gmail.com - Feature ------

# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all ="""
Name: Prabhat Soni
Current Title: Senior Software Engineer
Email: prabhatsn3@gmail.com
Phone: 9455811106
Location: Delhi, India
Portfolio: https://portfolio-psoni.vercel.app
GitHub: https://github.com/prabhatsn1
LinkedIn: https://www.linkedin.com/in/prabhatsn3

Professional Summary:
Results-driven Software Engineer with expertise in full-stack development, cloud computing, and DevOps. Skilled in building scalable web applications using React, TypeScript, and Azure Function Apps. Strong background in SQL, automation, and Agile methodologies. Proven ability to collaborate with cross-functional teams to deliver high-performance solutions that meet client requirements.

Experience:
- Senior Software Engineer, Optum Global Solution, Noida, India (06/2022 - Present)
  Collaborated with development and QA teams to design and implement scalable, high-performance solutions that met client requirements.
  Migrated legacy code to React, improving performance, scalability, maintainability, and user experience while reducing technical debt.
- Intern, Principal Global Services, Noida, India (01/2022 - 03/2022)
  Analyzed problems and worked with teams to develop solutions.
  Participated in workshops and presentations related to projects to gain knowledge.
- Teaching Assistant, Coding Ninja, Jhansi, India (10/2021 - 12/2021)
  Tutored struggling students individually and in small groups to reinforce learning concepts.

Education:
- B.Tech in Computer Science and Engineering, Bundelkhand Institute of Engineering & Technology (BIET), Jhansi (07/2018 - 06/2022)

Skills:
React, TypeScript, Full Stack Development, Python, UI/UX, Git, GitHub, Debugging, Troubleshooting, SQL, MySQL, PostgreSQL, SQLite, Azure Cloud, React Native

Projects:
- Google-Translator-Clone: Built in Next.js 14 using Microsoft Azure, Clerk, MongoDB, Mongoose, and OpenAI API.
- Zoom 2.0 Clone: Built in React Native with Clerk Auth, GetStream, and Expo.

Certifications:
- AZ-900: Microsoft Azure Fundamentals
- Ethical Hacking Training
- C# Unity Game Developer 2D and 3D
- Python Training from Udemy
"""
##<
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = "Optum Global Solution" # "", "Lala Company", "Google", "Snowflake", "Databricks"

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = "8"             # Any number between "1" to "10" including 1 and 10, put it in quotes ""
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = True         # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive







############################################################################################################
'''
THANK YOU for using my tool 😊! Wishing you the best in your job hunt 🙌🏻!

Sharing is caring! If you found this tool helpful, please share it with your peers 🥺. Your support keeps this project alive.

Support my work on <PATREON_LINK>. Together, we can help more job seekers.

As an independent developer, I pour my heart and soul into creating tools like this, driven by the genuine desire to make a positive impact.

Your support, whether through donations big or small or simply spreading the word, means the world to me and helps keep this project alive and thriving.

Gratefully yours 🙏🏻,
Sai Vignesh Golla
'''
############################################################################################################
