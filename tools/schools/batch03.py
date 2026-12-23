# Batch 3: QS order 41-60. Facts read on the schools' own pages 23 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-23'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)
ET='America/New_York'
TEST=lambda s:f'{s} needs an English test such as IELTS or TOEFL if your degree was not taught in English. Ask us for the exact score.'

NUSM=['MSc in Finance','MSc in Accounting and Financial Analytics','MSc in Management','MSc in Management and CEMS','MSc in Marketing Analytics and Insights','MSc in Strategic Analysis and Innovation','MSc in Human Capital Management and Analytics','MSc in Sustainable and Green Finance','MSc in Real Estate']
S('nus-business-school',short='NUS Business',site='https://bschool.nus.edu.sg/',route='gen-pg',main='msba',
 courses=[c('msba','Business Analytics',3,'MSc in Business Analytics'),'NUS MBA']+NUSM+['Executive MSc in Management'],
 facts="NUS asks for a bachelor's degree with good honours, or at least 2 years of related work, and strong maths. A GMAT or GRE with a good maths score is highly recommended. It gives no minimum.",src='msba.nus.edu.sg, Dec 2026',
 dates=dict(intake='August 2027',url='https://msba.nus.edu.sg/programme/',rounds=[('Applications close','2027-01-31')]))

S('minnesota-carlson',short='Carlson',site='https://carlsonschool.umn.edu/',route='us-direct',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'MS Supply Chain Management'),c('msba','Business Analytics',3,'MS Business Analytics and AI'),c('finance','Finance',2,'MS Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.5,m='median'),gmat=dict(avg=664),eng=dict(ielts=7,toefl=87,toeflNew=5,hard=1,note='Carlson also needs at least 6.5 in each IELTS part.'),work=dict(avg=4),note='These are class numbers, not minimums. The average GRE total in the class was 318.',src='carlsonschool.umn.edu, Dec 2026')),
  'MS Marketing','Master of Accountancy','Master of Applied Business Analytics','Master of Business Taxation','MA Human Resources and Industrial Relations','Online MBA','Executive MBA'],
 career=dict(s='86% got offers',big='86%',t='of MBA graduates from 2023 to 2025 had an offer within 90 days',by=[['Consulting','22%'],['Healthcare','17%'],['Finance','13%']],src='carlsonschool.umn.edu, Dec 2026'),
 aid=dict(s='Apply by 1 Feb',t='If you send a complete MBA application by 1 February 2027 and get in, Carlson promises you a scholarship.'),
 dates=dict(intake='Fall 2027',url='https://carlsonschool.umn.edu/graduate/mba/full-time/admissions/international-applicants',rounds=['2026-10-01','2026-12-01',('Round 3, last from outside the US','2027-02-01'),('Round 4, only if you live in the US','2027-04-01')]))

S('sda-bocconi',short='SDA Bocconi',site='https://www.sdabocconi.it/en/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(work=dict(avg=6),engNote='SDA Bocconi asks for proof of English such as TOEFL, IELTS or PTE.',note='You also need a GMAT, GRE or Executive Assessment. SDA Bocconi publishes no minimum score.',src='sdabocconi.it, Dec 2026')),
  'Executive MBA','Master in Fashion, Experience and Design Management','Master in Sustainability Management','Master in Arts Management and Administration','Executive Master in Luxury Management'],
 career=jobs(79,'of MBA graduates looking for work found a new job within 3 months',[],'sdabocconi.it, Dec 2026'),
 aid=dict(s='Based on merit',t='SDA Bocconi looks at your studies, your work and your selection results. You apply for awards in the online application portal by the same dates as the rounds.'),
 dates=dict(intake='September 2027',url='https://www.sdabocconi.it/en/mba-executive-mba/full-time-mba/admissions/admission-deadlines/',rounds=['2026-10-15','2027-01-14','2027-03-11','2027-04-28']))

S('university-of-sydney-business-school',short='Sydney',site='https://www.sydney.edu.au/business/',route='gen-pg',main='mba',
 courses=[c('management','Management',1,'Master of Management',dict(gmat=dict(avg=585),gmatOld=dict(avg=630),engNote=TEST('Sydney'),note='Sydney asks for an Australian credit average (65%) or equal. A GMAT is needed only if your marks are lower, and the numbers here are its class averages.',src='sydney.edu.au, Dec 2026')),
  c('mba','MBA',0,'MBA (Leadership and Enterprise)',dict(work=dict(min=3),engNote=TEST('Sydney'),note='Sydney asks for an Australian average of 65 or equal in your degree.',src='sydney.edu.au, Dec 2026')),
  'Master of Management (CEMS)','Master of Commerce','Master of Commerce (Extension)','Master of International Business','Master of Logistics and Supply Chain Management','Master of Professional Accounting and Business Performance','Master of Human Resource Management and Industrial Relations'],
 aid=dict(s='Ask in your essay',t="Sydney has MBA Director's Scholarships for students from Australia and abroad. There is no separate form: you ask for one in your statement of motivation."),
 dates=dict(intake='Semester 2, 2027',url='https://www.sydney.edu.au/courses/courses/pc/master-of-business-administration-leadership-and-enterprise.html',rounds=['2026-08-23','2026-09-27','2026-10-25','2026-11-29','2027-01-10','2027-02-28','2027-04-04',('Final round','2027-05-30')]))

S('mcgill-desautels',short='McGill',site='https://www.mcgill.ca/desautels/',route='gen-pg',main='mba',
 courses=[c('mma','Business Analytics',3,'Master of Management in Analytics'),c('mmf','Finance',2,'Master of Management in Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=100,hard=1,note='McGill also needs 7.0 in each IELTS part, or 20 in each TOEFL part.'),work=dict(avg=5),note='McGill needs a GMAT or GRE from everyone. The class average GMAT is 655, but McGill does not say if that is the new or the older test.',src='mcgill.ca, Dec 2026')),
  'Master of Management in Retailing','Global Manufacturing and Supply Chain Management','McGill-HEC Montreal Executive MBA','MBA and Law','Bachelor of Commerce'],
 career=jobs(83,'of the MBA Class of 2025 had a job within 6 months',[['Finance','33%'],['Technology','17%'],['Consulting','13%']],'mcgill.ca, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://www.mcgill.ca/desautels/programs/mba/admissions',rounds=['2026-11-15','2027-01-15',('Last for international','2027-03-15'),('Last for Canadians','2027-05-15')]))

S('skema-business-school',short='SKEMA',site='https://www.skema.edu/en',route='gen-pg',main='mim',
 courses=[c('supply-chain','Supply Chain',5,'MSc Global Supply Chain Management and Procurement'),
  c('marketing','Marketing',4,'MSc International Marketing and Business Development',dict(eng=dict(ielts=6,toefl=70,toeflNew=3.5,hard=1,note=''),note='SKEMA does not mention a GMAT for this course.',src='skema.edu, Dec 2026')),
  c('mim','Management',1,'Master in Management'),c('finance','Finance',2,'Master in Finance'),c('msba','Business Analytics',3),
  'MSc AI for Business Transformation','MSc Business Consulting and Decision Intelligence','MSc Corporate Financial Management','MSc Financial Markets and Investments','MSc Sustainable Finance and Fintech','MSc Auditing, Management Accounting and Information Systems','MSc International Business','MSc Strategic Management and Consulting','MSc Project Management for Business Development','MSc Product Management and UX Design','MSc Digital Marketing and AI','MSc Global Luxury and Management','MSc Luxury and Fashion Management','MSc Entrepreneurship and Innovation','MSc International Human Resources and Performance Management','MSc Sport, Event and Hospitality Management','MSc Cybersecurity Management and Consulting','Two-Year MSc','Global MBA','Global Executive MBA'],
 facts='For the Master in Management, SKEMA takes a GMAT, GRE, TAGE MAGE or CAT score, plus an English test. It gives no minimum score.',src='skema.edu, Dec 2026',
 career=dict(s='100% got jobs',big='100%',t='of job seekers from the MSc International Marketing and Business Development, Class of 2024, had a job within 6 months',by=[],src='skema.edu, Dec 2026'),
 aid=dict(s='Several awards',t='SKEMA has its own scholarships, each with its own rules. You can get one only once.'),
 dates=dict(intake='September 2027',url='https://www.skema.edu/programmes/master-in-management/admissions',roll=('15th of each month','SKEMA takes applications all through the year, with a deadline on the 15th of every month. You hear back within 4 weeks of it.')))

S('melbourne-business-school',short='Melbourne',site='https://mbs.edu/',route='gen-pg',main='mba',
 courses=[c('msba','Business Analytics',3,'Master of Business Analytics',dict(eng=dict(ielts=7,toefl=91,hard=1,note='Melbourne also needs at least 6.5 in each IELTS part.'),note='Work experience is not a must. The 2027 class is already closed to students applying from outside Australia.',src='mbs.edu, Dec 2026')),
  c('mba','MBA',0,'Full-time MBA',dict(gmat=dict(avg=635),gmatOld=dict(avg=680),greV=dict(min=152),greQ=dict(min=157),eng=dict(ielts=7,hard=1,note='Melbourne also needs at least 6.5 in each IELTS part.'),work=dict(min=2),workNote='The class average is 5 years.',note='The GMAT numbers are averages, and the minimum on the older test is 560. The GRE numbers are minimums.',src='mbs.edu, Dec 2026')),
  'Master of Applied Business Analytics','Master of Marketing','Master of Organisational Leadership','Part-time MBA','Online MBA','Executive MBA','Senior Executive MBA'],
 aid=dict(s='Automatic',t='Every MBA applicant is considered for a scholarship. One top award needs its own form.'),
 dates=dict(intake='2028',url='https://mbs.edu/degree-programs/full-time-mba',roll=('Next class: 2028','Melbourne says its next full-time MBA class is in 2028. It has not given the application dates yet.')))

S('audencia-business-school',short='Audencia',site='https://www.audencia.com/en',route='gen-pg',main='mba',
 courses=[c('marketing','Marketing',4,'MS Stratégies Digitales et Data Marketing'),c('supply-chain','Supply Chain',5,'MS Management Global des Achats et de la Supply Chain'),
  c('mim','Management',1,'Master in Management',dict(eng=dict(ielts=6,toefl=84,hard=1,note=''),note='An English-taught degree also counts as proof of English.',src='audencia.com, Dec 2026')),
  c('finance','Finance',2,'MS Stratégies Financières et Investissements Responsables'),
  c('mba','MBA',0,'International MBA',dict(eng=dict(ielts=6.5,toefl=84,hard=1,note=''),work=dict(min=3),note='An English-taught degree also counts as proof of English.',src='audencia.com, Dec 2026')),
  'MSc in Responsible Procurement and Supply Chain Management','MSc in Digital Marketing and Strategy','MSc in Data Science and AI for Marketing','MSc in Brand Strategy and Product Management','MSc in Corporate Finance and Investment Banking','MSc in Data Management in Corporate Finance','MSc in Business Strategy and Consulting','MSc in Business Development and Growth Hacking','MSc in Digital Business and Data Management','MSc in International Management and Business','MSc in Management for Sustainable Business','MSc in Food and Agribusiness Management','MSc in Cultural and Arts Management','MSc in Public Policy and International Cooperation','MSc in Human Resource Management and People Development','Executive MBA'],
 career=jobs(88,'of Master in Management graduates in the 2024 survey had a job within 6 months',[],'audencia.com, Dec 2026'),
 aid=dict(s='Apply early',t='Audencia rewards early applications for the September 2027 class. Students from abroad can also check awards through Campus France.'),
 dates=dict(intake='September 2027',url='https://www.audencia.com/en/our-programs/international-mba/overview',roll=('Open until June','Audencia takes MBA applications until June 2027 and can close early when the class is full. It strongly advises you to apply before 31 January 2027.')))

S('national-university-of-singapore-nus',short='NUS',site='https://mba.nus.edu.sg/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'NUS MBA',dict(gmat=dict(avg=615),gmatOld=dict(avg=670),eng=dict(ielts=7,toefl=100,hard=1,note=''),work=dict(min=2),workNote='The class average is 6 years.',note='The GMAT numbers are class averages. You can also use a GRE or Executive Assessment.',src='mba.nus.edu.sg, Dec 2026')),
  'Part-time MBA','MSc in Business Analytics']+NUSM,
 aid=dict(s='Apply early',t='NUS looks at MBA scholarships as applications come in, so earlier is better. You tick a box in the application form to be considered.'),
 dates=dict(intake='August 2027',url='https://mba.nus.edu.sg/admissions-and-funding/',rounds=['2026-10-29','2027-01-20','2027-03-31']))

CR=dict(ielts=6.5,hard=1,note='Cranfield also needs at least 5.5 in each IELTS part.')
S('cranfield-school-of-management',short='Cranfield',site='https://www.cranfield.ac.uk/som',route='uk-direct',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'MSc Logistics and Supply Chain Management'),c('marketing','Marketing',4,'MSc Strategic Marketing'),
  c('management','Management',1,'MSc Management',dict(eng=CR,note='Cranfield asks for a UK first or second class degree, or equal.',src='cranfield.ac.uk, Dec 2026')),
  c('finance','Finance',2,'MSc Finance'),
  c('mba','MBA',0,'Full-time MBA',dict(gmat=dict(avg=635),gmatOld=dict(avg=680),eng=CR,work=dict(min=3),note='The GMAT numbers are class averages, and a GMAT is not a must. You can take the Cranfield test instead.',src='cranfield.ac.uk, Dec 2026')),
  'MSc Banking, Economics and Finance','MSc Business Data Analytics','MSc Procurement and Supply Chain Management','MSc Management and Leadership (part-time)','Executive MBA'],
 aid=dict(s='After your offer',t='MSc students from abroad can apply for a Cranfield scholarship once they hold an offer. The MBA has its own set of awards.'),
 dates=dict(intake='September 2027',url='https://www.cranfield.ac.uk/som/application-information',roll=('Open, apply early','Cranfield sets no fixed application deadline. Places are limited, so it tells you to apply as early as possible. Classes start on 27 September 2027.')))

S('whu-otto-beisheim',short='WHU',site='https://www.whu.edu/en/',route='de-daad',main='mim',
 courses=[c('mim','Management',1,'Master in Management',dict(gmat=dict(min=555),greV=dict(min=158),greQ=dict(min=158),eng=dict(ielts=7.5,toefl=100,toeflNew=5.5,hard=1,note=''),note="WHU asks for at least these scores, in a GMAT or a GRE. You need a bachelor's in business or economics with at least 180 ECTS credits. Students with a degree from India also need an APS certificate for the visa.",src='whu.edu, Dec 2026')),
  c('finance','Finance',2,'Master in Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=100,toeflNew=5.5,hard=1,note='WHU also needs at least 6.5 in each IELTS part.'),work=dict(min=2),workNote='The class average is 6 years.',note='A GMAT or GRE is one of several ways to show you fit. WHU gives no minimum score for the MBA.',src='whu.edu, Dec 2026')),
  'Master in International Business','Master in Entrepreneurship','Part-Time Master in Management','Part-Time MBA','Global Online MBA','Kellogg-WHU Executive MBA'],
 aid=dict(s='Apply by 31 March',t='The scholarship deadline for the 2027 Master in Management class is 31 March 2027.'),
 dates=dict(intake='Autumn 2027',url='https://www.whu.edu/en/programs/master-of-science-programs/master-in-management/application-admissions/',rounds=[('If you need a student visa','2027-04-30'),('If you need no visa','2027-05-31')]))

TR=dict(eng=dict(ielts=6.5,toefl=90,hard=1,note='Trinity also needs at least 6.0 in each IELTS part.'),note='Trinity asks for a 2:1 degree or equal. A GMAT is not needed when you apply.',src='tcd.ie, Dec 2026')
S('trinity-business-school',short='Trinity',site='https://www.tcd.ie/business/',route='ie-pg',main='supply-chain',
 courses=[c('supply-chain','Supply Chain',5,'MSc Operations and Supply Chain Management',TR),c('msba','Business Analytics',3,'MSc Business Analytics and AI for Management',TR),
  c('marketing','Marketing',4,'MSc Marketing',dict(eng=dict(ielts=7,hard=1,note='Trinity also needs at least 6.5 in each IELTS part.'),note=TR['note'],src=TR['src'])),
  'MSc Management','MSc International Management','MSc Finance','MSc Financial Risk Management','MSc Accounting and Analytics','MSc Law and Finance','MSc Digital Marketing Strategy','MSc Entrepreneurship and Innovation','MSc Human Resource Management','MSc Responsible Business and Sustainability'],
 career=jobs(88,'of MSc Operations and Supply Chain Management graduates had a job 9 months after graduating',[],'tcd.ie, Dec 2026'),
 dates=dict(intake='September 2027',url='https://www.tcd.ie/media/tcd/business/pdfs/MSc-brochure-2027-28.pdf',rounds=[('Applications close','2027-07-31')]))

S('mannheim-business-school',short='Mannheim',site='https://www.mannheim-business-school.com/en/',route='de-daad',main='mba',
 courses=[c('mim','Management',1,'Mannheim Master in Management'),
  c('msba','Business Analytics',3,'Mannheim Master in Management Analytics and AI'),
  c('mba','MBA',0,'Mannheim Full-Time MBA',dict(gmat=dict(min=565),eng=dict(ielts=7,toeflNew=4.5,hard=1,note=''),work=dict(min=3),workNote='Most students have 7 or 8 years.',note='The GMAT number is the score Mannheim advises. A GRE also works.',src='mannheim-business-school.com, Dec 2026')),
  'Mannheim Master in Finance, Accounting and Taxation','Mannheim Master in Operations and Supply Chain Management','Mannheim Master in Sustainable Business and Technology','Mannheim Master of Accounting and Taxation','Master in Economic and Business Education','Mannheim Part-Time MBA','Mannheim Executive MBA','ESSEC and Mannheim Executive MBA'],
 career=jobs(93,'of the MBA Class of 2023 accepted a job after graduating',[],'mannheim-business-school.com, Dec 2026'),
 aid=dict(s='Apply early',t='Mannheim has seven kinds of MBA scholarship and you can apply for one. Most are given in the order applications arrive.'),
 dates=dict(intake='2027',url='https://www.mannheim-business-school.com/en/mba-master-and-courses/mba-programs/mannheim-full-time-mba/admissions/',rounds=['2026-11-30','2027-01-31',('Round 3, last if you need APS (India)','2027-04-30'),('Round 4, last if you need a visa','2027-05-31'),'2027-07-31']))

LA=dict(ielts=6.5,hard=1,note='Lancaster also needs at least 6.0 in each IELTS part.')
S('lancaster-university-management-school',short='Lancaster',site='https://www.lancaster.ac.uk/lums/',route='uk-direct',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'MSc Logistics and Supply Chain Management'),c('marketing','Marketing',4,'MSc Marketing'),c('finance','Finance',2,'MSc Finance'),c('msba','Business Analytics',3,'MSc Business Analytics'),
  c('management','Management',1,'MSc Management',dict(eng=LA,workNote='Not needed. You should have no more than 2 years as a manager.',note='Lancaster asks for a UK 2:2 degree or equal, in any subject.',src='lancaster.ac.uk, Dec 2026')),
  c('mba','MBA',0,'Full-time MBA',dict(eng=LA,work=dict(min=3),note='Lancaster asks for a UK 2:2 degree or equal, in any subject.',src='lancaster.ac.uk, Dec 2026')),
  'MSc Accounting and Finance','MSc Financial Management','MSc Financial Technologies and AI','MSc Investment Management and Financial Analysis','MSc Money, Banking and Finance','MSc Management and Artificial Intelligence','MSc Advanced Management, Consulting and Change','MSc International Business and Strategic Management','MSc Business Innovation and Entrepreneurial Management','MSc Digital and Social Media Marketing','MSc Human Resource Management','MSc Information Systems and Digital Business Innovation','MSc Project Management','MSc Healthcare Leadership','MRes Management Science','Executive MBA','PhD'],
 aid=dict(s='One for India',t="Lancaster has a scholarship for students from India who start a taught master's. It also has awards for strong marks and for MBA students."),
 dates=dict(intake='October 2027',url='https://www.lancaster.ac.uk/study/postgraduate/applying-for-postgraduate-study/',rounds=[('Applications close','2027-07-28')]))

S('imd',short='IMD',site='https://www.imd.org/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'IMD MBA',dict(gmat=dict(min=555),gmatOld=dict(min=600),work=dict(min=2),workNote='The class average is 6 years.',engNote='IMD asks for no English test score. It checks your English on the assessment day.',note='The GMAT numbers are the scores IMD advises, or a GRE total of 320. The class average GMAT is 615.',src='imd.org, Dec 2026')),
  'Executive MBA','MSc in Sustainable Management and Technology','Executive Master in Sustainable Business Transformation','Executive Master in AI and Digital Business Transformation'],
 career=offers(2025,78,[],'imd.org, Dec 2026'),
 aid=dict(s='Nearly half get one',t='About 48% of IMD MBA students get a scholarship or bursary. Some are for merit and some for need.'),
 dates=dict(intake='2028',url='https://www.imd.org/degree/mba/admissions/admission-process/',rounds=['2027-01-26','2027-03-16','2027-05-04','2027-07-13','2027-09-07','2027-10-12']))

S('johns-hopkins-carey-business-school',short='Johns Hopkins',site='https://carey.jhu.edu/',route='us-direct',main='mba',
 courses=[c('marketing','Marketing',4,'MS Marketing'),
  c('mba','MBA',0,'Full-time MBA',dict(eng=dict(ielts=7,toefl=100,hard=1,note='These are the scores Carey prefers.'),workNote='Not a must, but applicants with at least 2 years stand out most.',note='Carey needs a GMAT or GRE unless it gives you a waiver. It publishes no class average.',src='carey.jhu.edu, Dec 2026')),
  'MS Business Analytics and Artificial Intelligence','MS Finance','MS Management','MS Health Care Management','MS Information Systems and Artificial Intelligence for Business','MS Real Estate and Infrastructure','Accelerated MBA','Flexible MBA','Executive MBA'],
 career=jobs(91,'of the MBA Class of 2025 accepted a job within 90 days',[],'carey.jhu.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://carey.jhu.edu/admissions/deadlines',rounds=[('Early action','2026-09-09'),('Round 1','2026-10-21'),('Round 2, advised for international','2027-01-06'),('Round 3','2027-03-17'),('Round 4','2027-05-26')]))

DN='Durham asks for a UK first or 2:1 degree, or equal. From India that means 55% to 65%, depending on your college.'
S('durham-university-business-school',short='Durham',site='https://www.durham.ac.uk/business/',route='uk-rg',main='mba',
 courses=[c('marketing','Marketing',4,'MSc Marketing'),c('supply-chain','Supply Chain',5,'MSc Supply Chain and Logistics Management'),c('management','Management',1,'MSc Management'),c('msba','Business Analytics',3,'MSc Business Analytics'),c('finance','Finance',2,'MSc Finance'),
  c('mba','MBA',0,'The Durham MBA (Full-time)',dict(work=dict(min=3),workNote='It should include managing people or projects.',engNote=TEST('Durham'),note=DN,src='durham.ac.uk, Dec 2026')),
  'MSc Management and Finance','MSc Management (Consulting)','MSc Management (Entrepreneurship)','MSc Finance (Economics and Finance)','MSc International Business','MSc Accounting','MSc Economics','MSc Behavioural Economics','MSc Islamic Finance','The Durham MBA (Online)','DBA','PhD'],
 aid=dict(s='For top applicants',t='Durham has a set of scholarships for its strongest MBA applicants. Each one has its own rules.'),
 dates=dict(intake='September 2027',url='https://www.durham.ac.uk/business/courses/management-n2p109/',roll=('Open, apply early','Durham gives no closing date. Applications for its 2027 master\'s courses opened on 1 October 2026, and it tells you to apply early because places go fast.')))

S('arizona-state-carey',short='ASU Carey',site='https://wpcarey.asu.edu/',route='us-direct',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'MS Supply Chain Management'),c('msba','Business Analytics',3,'MS Business Analytics'),c('finance','Finance',2,'MS Finance'),
  c('mba','MBA',0,'Full-time MBA',dict(gpa=dict(avg4=3.6),gmat=dict(avg=645),work=dict(avg=6.2),engNote=TEST('ASU'),note='These are class averages, not minimums. The average GRE total was 314.',src='wpcarey.asu.edu, Dec 2026')),
  'MS Artificial Intelligence in Business','MS Management','MS Information Systems Management','MS Economics','MS Entrepreneurship and Innovation','Master of Accountancy and Data Analytics','Master of Taxation and Data Analytics','Master of Real Estate Development','Online MBA','Executive MBA'],
 career=jobs(88,'of the MBA Class of 2026 had a job within 90 days of graduating',[],'wpcarey.asu.edu, Dec 2026'),
 aid=dict(s='Over 95% get one',t='Over 95% of full-time MBA students at W. P. Carey get some scholarship funding.'),
 dates=dict(intake='Fall 2027',url='https://wpcarey.asu.edu/mba-programs/full-time',rounds=['2026-10-15','2026-12-01',('Round 3, priority for international','2027-02-01'),'2027-04-01']))

S('school-of-management-technical-university-of-munich-tum',short='TUM',site='https://www.mgt.tum.de/',route='de-daad',main='mim',
 courses=[c('mim','Management',1,'Master in Management'),
  'Master in Management and Technology','Master in Management and Digital Technology','Master in Finance and Information Management','Master in Consumer Science','Master in Sustainable Management and Technology'],
 facts="With a bachelor's from India you must send a GMAT at the 65th percentile or higher (better than 65% of test takers). TUM does not waive this and does not take a GRE. An IELTS or TOEFL can prove your English, but Duolingo does not count.",src='mgt.tum.de, Dec 2026',
 dates=dict(intake='winter semester 2027',url='https://www.mgt.tum.de/programs/master-in-management/munich/how-to-apply',rounds=[('Applications close (they open 1 April)','2027-05-31')]))

S('grenoble-ecole-de-management',short='Grenoble',site='https://www.grenoble-em.com/en/',route='gen-pg',main='mba',
 courses=[c('mim','Management',1,'Master in Management',dict(eng=dict(ielts=6,toefl=80,hard=1,note=''),note='A GMAT, GRE or CAT is recommended, not a must.',src='grenoble-em.com, Dec 2026')),
  c('marketing','Marketing',4),c('finance','Finance',2),
  c('mba','MBA',0,'Global MBA',dict(eng=dict(ielts=6,toefl=80,hard=1,note=''),work=dict(min=3),note='A GMAT or GRE is not needed, but you can send one to support your application.',src='grenoble-em.com, Dec 2026')),
  'MSc Finance and Investment Banking','MSc Financial Markets and Risk Management','MSc Sustainable Financial Management','MSc Accounting, Auditing and Performance Management','MSc Marketing Strategy, Brand and Product Management','MSc International Marketing and Business Development','MSc Digital Marketing and Data Analytics','MSc Managing with Data and AI','MSc Management in International Business','MSc International Human Resource Management','MSc International Project Management','MSc in Global Supply Chain Management','MSc Fashion, Design and Luxury Management','MSc Management of Sports and Outdoor Market','MSc Energy Business and Climate Strategy','MSc Innovation and Entrepreneurship'],
 career=jobs(99,'of the Master in Management Class of 2024 found a job within 6 months',[],'grenoble-em.com, Dec 2026'),
 aid=dict(s='Apply early',t='Early MBA applicants get a set scholarship, and the last date for it is 30 April 2027. You can ask for a bigger one with a short essay, but you get only one.'),
 dates=dict(intake='September 2027',url='https://www.grenoble-em.com/en/programs/mba/',roll=('Open until full','Grenoble takes applications all through the year, while places last. Applying early is better, above all if you need a visa.')))
