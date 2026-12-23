# Batch 2: QS order 21-40. Facts read on the schools' own pages 22 and 23 Dec 2026; "Clear Admit" where that report was used.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-23' # school-dates.js holds 2026-12-22 for Fuqua, its last full read
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)
ET,CT,PT,UK,IT='America/New_York','America/Chicago','America/Los_Angeles','Europe/London','Europe/Rome'
TEST=lambda s:f'{s} needs an English test such as IELTS or TOEFL if your degree was not taught in English. It gives no minimum score.'

IC=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='Imperial also needs at least 6.5 in each IELTS part.')
IS='imperial.ac.uk, Dec 2026'
S('imperial-business-school',short='Imperial',site='https://www.imperial.ac.uk/business-school/',route='uk-rg',main='mba',
 courses=[c('marketing','Marketing',4,'MSc Strategic Marketing'),
  c('mim','Management',1,'MSc in Management',dict(gmatOld=dict(min=600),eng=IC,note='A GMAT is recommended, not a must. The GMAT number is the score Imperial advises.',src=IS)),
  c('msba','Business Analytics',3,'MSc Business Analytics and AI'),
  c('finance','Finance',2,'MSc Finance',dict(gmatOld=dict(avg=645),eng=IC,note='A GMAT is optional. Imperial advises 600 or above on the older test, and the class average is 645.',src=IS)),
  c('mba','MBA',0,'Full-Time MBA',dict(gmat=dict(min=555),gmatOld=dict(min=600),greV=dict(min=156),greQ=dict(min=158),eng=IC,work=dict(min=3),workNote='The class average is 6 years.',note='Imperial asks for a UK 2:2 (second class) degree or equal. The GMAT and GRE numbers are the scores it asks for.',src=IS)),
  'MSc Finance and Accounting','MSc Financial Technology','MSc Investment and Wealth Management','MSc Risk Management and Financial Engineering','MSc Economics and Strategy for Business','MSc AI, Economics and Policy','MSc Climate Change, Management and Finance','MSc Global Health Management','MSc Innovation, Entrepreneurship and Management','Weekend MBA','Executive MBA','Global Online MBA','BSc Economics, Finance and Data Science','PhD'],
 career=dict(s='35% in tech',big='35%',t='of the MBA Class of 2025 went into technology jobs, and 73% found work in the UK',by=[],src=IS),
 aid=dict(s='Apply early',t='Imperial has a range of MBA scholarships. It tells applicants to apply early.'),
 dates=dict(intake='September 2027',url='https://www.imperial.ac.uk/business-school/study/mba/full-time-mba/',rounds=['2026-09-22','2027-01-12','2027-03-16','2027-05-11']))

S('usc-marshall',short='USC Marshall',site='https://www.marshall.usc.edu/',route='us-direct',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'MS Global Supply Chain Management'),c('marketing','Marketing',4,'MS Marketing'),c('msba','Business Analytics',3,'MS Business Analytics'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.55),gmatOld=dict(avg=742),work=dict(avg=6),engNote=TEST('USC Marshall'),note='A GMAT or GRE is optional. The average GRE total in the class was 322.',src='marshall.usc.edu, Dec 2026')),
  c('finance','Finance',2,'MS Finance'),
  'MS Entrepreneurship and Innovation','MS Social Entrepreneurship','Master of Accounting','Master of Business Taxation','One-Year International MBA (IBEAR)','Part-Time MBA','Online MBA','Executive MBA','World Bachelor in Business','PhD'],
 career=jobs(71,'of the MBA Class of 2025 had a job within 90 days of graduating',[],'marshall.usc.edu, Dec 2026'),
 aid=dict(s='Mostly automatic',t='Every admitted MBA student is considered for a range of scholarships, and you hear with your admission decision. A few awards have their own steps.'),
 dates=dict(intake='Fall 2027',url='https://www.marshall.usc.edu/programs/graduate-programs/mba-programs/full-time-mba/admissions',rounds=['2026-10-15','2027-01-05','2027-03-01','2027-04-15']))

S('emlyon-business-school',short='emlyon',site='https://em-lyon.com/en',route='gen-pg',main='mim',
 courses=[c('supply-chain','Supply Chain',5,'MSc in Supply Chain and Operations Management'),c('marketing','Marketing',4,'Master in Digital Marketing and Data Analytics'),
  c('mim','Management',1,'Master in Management'),
  c('finance','Finance',2,'Master in Finance'),c('msba','Business Analytics',3,'Master in Data Science and AI Strategy'),
  c('mba','MBA',0,'International MBA',dict(work=dict(min=3),note='emlyon asks MBA applicants for a GMAT, GRE or TAGE MAGE test but publishes no minimum score.',src='em-lyon.com, Dec 2026')),
  'Master in Management, Finance and Tech','Master in Strategy and Consulting','Master in Sports, Entertainment and Lifestyle','MSc in Luxury Management and Marketing','MSc in International Marketing and Business Development','MSc in Branding and Communication','MSc in Global Innovation and Entrepreneurship','MSc in Healthcare Innovation and Data Science','MSc in Strategic Intelligence and Global Risks','MSc in Management of Energy Transitions','MSc in International Hospitality Management','MSc in Global Sales Excellence','Executive MBA','Global BBA'],
 facts='emlyon takes a GMAT, GRE, TAGE MAGE or its own online test for the Master in Management. Students from India can also use a CAT score. It gives no minimum, and advises a C1 (advanced) level of English.',src='em-lyon.com, Dec 2026',
 career=jobs(90,'of the Master in Management Class of 2025 had a job within 3 months',[['Consulting, audit','38%'],['Finance','19%'],['Industry','14%']],'em-lyon.com, Dec 2026'),
 dates=dict(intake='September 2027',url='https://em-lyon.com/en/master-in-management',roll=('Open until April','emlyon takes applications for the 2027 class from September 2026 to April 2027, while places last.')))

S('duke-fuqua',short='Duke Fuqua',site='https://www.fuqua.duke.edu/',route='us-direct',main='mba',
 courses=[c('mqm','Business Analytics',3,'Master of Quantitative Management'),c('mms','Management',1,'Master of Management Studies'),
  c('mba','MBA',0,'Daytime MBA',dict(gmat=dict(r=[605,715]),work=dict(avg=6),engNote='Fuqua does not use IELTS or TOEFL scores.',note='Most students had a US GPA of 3.15 to 3.90 and a GRE total of 307 to 330. Fuqua sets no minimum.',src='fuqua.duke.edu, Dec 2026')),
  'MMS at Duke Kunshan University','Online MS in Quantitative Management','Master of Business, Climate and Sustainability','Weekend Executive MBA','PhD'],
 career=offers(2026,'86.9',[['Consulting','33%'],['Finance','19%'],['Technology','16%']],'Fuqua report via Clear Admit, Dec 2026'),
 aid=dict(s='Based on merit',t='Fuqua gives merit scholarships. Every admitted student is considered automatically.'),
 dates=dict(intake='Fall 2027',url='https://www.fuqua.duke.edu/programs/daytime-mba/admissions-facts-dates',tz=ET,rounds=[('Early action','2026-09-02 23:59'),('Round 1','2026-09-30 23:59'),('Round 2','2027-01-05 23:59'),('Round 3','2027-03-25 23:59')]))

LE=dict(ielts=7,toeflNew=5,hard=1,note='LSE also needs at least 6.5 in each IELTS part.')
S('london-school-of-economics',short='LSE',site='https://www.lse.ac.uk/',route='uk-rg',main='mim',
 courses=[c('finance','Finance',2,'MSc Finance',dict(eng=LE,note='LSE asks for a 2:1 degree or equal. If your degree is not from the UK you need a GMAT or GRE, and the GMAT is strongly preferred. There is no published minimum score.',src='lse.ac.uk, Dec 2026')),
  c('marketing','Marketing',4,'MSc Marketing'),
  c('mim','Management',1,"Master's in Management",dict(eng=LE,note='LSE asks for a 2:1 degree or equal, from any subject. A GMAT or GRE can help show your maths level.',workNote='Not required. Less than 12 months is ideal.',src='lse.ac.uk, Dec 2026')),
  "Global Master's in Management",'MSc Management, Strategy and Economic Analysis','MSc Management of Information Systems and Digital Innovation','MSc Human Resources and Organisations','MSc Social Innovation and Entrepreneurship','MSc Accounting and Finance','MSc Accounting and Data Analytics','MSc Finance and Economics','MSc Finance and Private Equity','MSc Finance and Risk','MSc Financial Mathematics','MSc Law and Finance','MSc Economics','TRIUM Global Executive MBA'],
 aid=dict(s='Based on need',t='The LSE Graduate Support Scheme looks at financial need, not marks. You apply for it online after you apply for your course. The funding deadline for the 2027 class is 22 April 2027.'),
 dates=dict(intake='September 2027',url='https://www.lse.ac.uk/study-at-lse/graduate/masters-in-management',roll=('Open until full','LSE takes applications all through the year and closes a course when it is full, so earlier is better. To be considered for LSE funding, apply by 22 April 2027.')))

ME=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='Manchester also needs at least 6.0 in each IELTS part.')
S('alliance-manchester-business-school',short='Manchester',site='https://www.alliancembs.manchester.ac.uk/',route='uk-rg',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'MSc Operations, Project and Supply Chain Management'),c('marketing','Marketing',4,'MSc Marketing'),c('management','Management',1,'MSc Management'),
  c('msba','Business Analytics',3,'MSc Business Analytics and AI'),c('finance','Finance',2,'MSc Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(eng=ME,work=dict(min=3),workNote='The class average is 7 years.',note='Manchester asks for a first or 2:1 degree, and a GMAT, GRE or its own test. It publishes no minimum test score.',src='alliancembs.manchester.ac.uk, Dec 2026')),
  'MSc Accounting','MSc Accounting and Finance','MSc Quantitative Finance','MSc Financial Management (part-time)','MSc International Business and Management','MSc Business Analysis and Strategic Management','MSc Sustainable Business','MSc Innovation Management and Entrepreneurship','MSc Digital Marketing','MSc Digital Transformation','MSc Human Resource Management','MSc Organisational Psychology','MSc Business Psychology','Global Part-time MBA','Global Executive MBA','PhD'],
 career=jobs(94,'of the MBA Class of 2024 had a job within 3 months',[['Finance','25%'],['Technology','20%'],['Consulting','12%']],'alliancembs.manchester.ac.uk, Dec 2026'),
 aid=dict(s='Competitive',t='Manchester has competitive MBA scholarships. You can hold one at a time.'),
 dates=dict(intake='September 2027',url='https://www.alliancembs.manchester.ac.uk/study/mba/full-time-mba/how-to-apply/',tz=UK,rounds=['2026-10-01 17:00','2026-11-01 17:00','2026-12-01 17:00','2027-01-04 17:00','2027-02-01 17:00','2027-03-01 17:00','2027-04-01 17:00',('Round 8, last for international','2027-05-09 17:00')]))

S('chicago-booth',short='Chicago Booth',site='https://www.chicagobooth.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.6),gmat=dict(avg=675,m='median'),gmatOld=dict(avg=740,m='median'),greV=dict(avg=161,m='median'),greQ=dict(avg=163,m='median'),work=dict(avg=6),note='These are class numbers. Booth sets no minimum score.',src='Booth class profile via Clear Admit, Dec 2026')),
  'Master in Management','Master in Finance','Accelerated MBA','Evening and Weekend MBA','Executive MBA','JD/MBA','MD/MBA','MBA and MA in International Relations','MBA and MPP','MBA and Computer Science','PhD'],
 career=offers(2026,'92.4',[['Finance','36.5%'],['Consulting','32.1%'],['Technology','20%']],'Booth report via Clear Admit, Dec 2026'),
 aid=dict(s='Based on merit',t='Booth gives merit scholarships. Every applicant is considered.'),
 dates=dict(intake='Fall 2027',url='https://www.chicagobooth.edu/mba/full-time/admissions/how-to-apply',tz=CT,rounds=['2026-09-15 23:59','2027-01-07 23:59','2027-04-01 23:59']))

S('carnegie-mellon-tepper',short='CMU Tepper',site='https://www.cmu.edu/tepper/',route='us-direct',main='mba',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.33),gmat=dict(r=[595,715]),gmatOld=dict(r=[700,740]),greV=dict(r=[152,166]),greQ=dict(r=[156,170]),eng=dict(ielts=7,toeflNew=5,note=''),work=dict(avg=5.2),note='These are class numbers, not minimums.',src='cmu.edu, Dec 2026')),
  'MS in Management','MS in Computational Finance','Part-Time Online Hybrid MBA','PhD'],
 career=offers(2025,83,[['Consulting','35.1%'],['Finance','19.8%'],['Marketing','12.6%']],'cmu.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Tepper gives merit scholarships. Every full-time MBA applicant is considered, with no separate form.'),
 dates=dict(intake='Fall 2027',url='https://www.cmu.edu/tepper/programs/mba/admissions/apply-full-time-mba',rounds=['2026-09-30','2027-01-08',('Round 3, last for international','2027-03-03'),'2027-05-05','2027-06-15']))

S('nyu-stern',short='NYU Stern',site='https://www.stern.nyu.edu/',route='us-direct',main='mba',
 courses=[c('finance','Finance',2,'MS in Global Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.63),gmat=dict(r=[635,725]),gmatOld=dict(r=[694,758]),greV=dict(r=[158,169]),greQ=dict(r=[160,170]),work=dict(avg=5),engNote='Some international students need an IELTS, TOEFL or Duolingo test. Stern gives no minimum score.',note='These are class numbers, not minimums.',src='stern.nyu.edu, Dec 2026')),
  'Andre Koo Technology and Entrepreneurship MBA','Luxury and Retail MBA','One-year MBA at NYU Abu Dhabi','Part-Time MBA','Executive MBA','MS in Quantitative Finance','MS in Fintech','MS in Business Analytics and AI','MS in Data Analytics and Business Computing','MS in Marketing and Retail Science','MS in Organization Management and Strategy','MS in Quantitative Economics','MS in Accounting',"Online Master's in Management",'BS in Business','PhD'],
 career=offers(2026,90,[['Finance','34.1%'],['Consulting','26.7%'],['Technology','14.7%']],'stern.nyu.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Stern gives most MBA scholarships for merit, to about 1 in 4 or 5 admitted students. International students are considered too, with no extra form.'),
 dates=dict(intake='Fall 2027',url='https://www.stern.nyu.edu/programs-admissions/full-time-mba/admissions/deadlines',tz=ET,rounds=['2026-09-15 23:59','2026-10-15 23:59','2027-01-15 23:59','2027-04-15 23:59']))

S('cornell-johnson',short='Cornell Johnson',site='https://business.cornell.edu/',route='us-direct',main='mba',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics'),
  c('mba','MBA',0,'Cornell MBA',dict(gpa=dict(avg4=3.32,m='median'),gmat=dict(avg=645,m='median'),work=dict(avg=5.5),engNote=TEST('Cornell'),note='These are class numbers, not minimums.',src='business.cornell.edu, Dec 2026')),
  'Johnson Cornell Tech MBA','CEMS Master in International Management',"Master's in Accounting (MPS)",'Executive MBA Americas','Executive MBA New York City',"Bachelor's in Applied Economics and Management","Bachelor's in Hotel Administration"],
 career=offers(2025,85,[['Finance','41%'],['Consulting','28%'],['Technology','11%']],'business.cornell.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Johnson gives merit scholarships, decided with your admission. Some of them are only for US citizens or permanent residents.'),
 dates=dict(intake='Fall 2027',url='https://business.cornell.edu/admissions/graduate/mba/application-guide/important-dates/',tz=ET,rounds=['2026-09-17 23:59','2027-01-05 23:59','2027-04-06 23:59']))

S('edhec-business-school',short='EDHEC',site='https://www.edhec.edu/en',route='gen-pg',main='mba',
 courses=[c('marketing','Marketing',4,'MSc in Marketing Management'),c('mim','Management',1,'Master in Management'),c('finance','Finance',2,'MSc in International Finance'),c('msba','Business Analytics',3,'MSc in Data Analytics and AI'),
  c('mba','MBA',0,'Global MBA',dict(eng=dict(ielts=6.5,toefl=95,hard=1,note=''),work=dict(min=3),workNote='The class average is 7 years.',note='EDHEC gives no GMAT or GRE minimum.',src='edhec.edu, Dec 2026')),
  'MSc in Corporate Finance and Banking','MSc in Financial Engineering','MSc in Accounting and Finance','MSc in Climate Change and Sustainable Finance','MSc in Strategy, Organisation and Consulting','MSc in Marketing Analytics','MSc in Entrepreneurship and Innovation','MSc in Sustainable Business Transformation','MSc in Creative Industries, Entertainment and Arts Management','MSc and Global MBA Double Degree','Executive MBA','Online MBA','International BBA'],
 career=dict(s='75% hired early',big='75%',t="of job contracts for the Master's Class of 2024 (not the MBA) were signed before or within 2 months of graduating",by=[['Finance','36%'],['Consulting','25%'],['Technology','6%']],src='edhec.edu, Dec 2026'),
 aid=dict(s='Automatic',t='There is no separate form. If your MBA application meets the rules for one of the awards, EDHEC gives it to you. Apply by 31 January for this.'),
 dates=dict(intake='September 2027',url='https://www.edhec.edu/en/programmes/mba-emba/global-mba',roll=('Open until 30 June','EDHEC takes MBA applications all through the year. Apply before 30 June to start in September, and by 31 January for a scholarship.')))

S('washington-foster',short='UW Foster',site='https://foster.uw.edu/',route='us-direct',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'Master of Supply Chain Management'),c('msba','Business Analytics',3,'MS in Business Analytics'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.34,m='median'),gmat=dict(r=[571,705]),greV=dict(r=[156,167]),greQ=dict(r=[154,170]),eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note=''),work=dict(r=[4,9]),note='The middle GMAT score in the class was 655.',src='foster.uw.edu, Dec 2026')),
  'MS in Finance','MS in Information Systems','MS in Entrepreneurship','MS in Taxation','Master of Professional Accounting','Evening MBA','Hybrid MBA','Executive MBA','Global Executive MBA','Undergraduate business','PhD'],
 career=offers(2025,'77.9',[['Technology','40.5%'],['Consulting','25.7%'],['Retail','10.8%']],'foster.uw.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Foster gives merit scholarships. Every applicant is considered automatically.'),
 dates=dict(intake='Fall 2027',url='https://foster.uw.edu/academics/degree-programs/full-time-mba/admissions/',tz=PT,rounds=['2026-10-01 23:59',('Round 2, last for international','2027-01-05 23:59'),'2027-03-23 23:59']))

BO=lambda n:dict(eng=dict(ielts=6.5,toefl=88,toeflNew=4.5,hard=1,note='Bocconi also needs at least 6.0 in each IELTS part. A few double degree tracks need a higher level.'),note=n,src='unibocconi.it, Dec 2026')
S('bocconi-university',short='Bocconi',site='https://www.unibocconi.it/en',route='gen-pg',
 courses=[c('im','Management',1,'MSc International Management',BO('Bocconi asks for a GMAT, a GRE or its own test, and publishes no minimum score.')),
  c('finance','Finance',2,'MSc Finance',BO('Bocconi asks for a GMAT, a GRE or its own test, and publishes no minimum score.')),
  'MSc Marketing Management','MSc Accounting and Financial Management','MSc Data Science and Business Analytics','MSc Artificial Intelligence','MSc Data Analytics and AI in Health Sciences','MSc Innovation, Technology and Entrepreneurship','MSc Economics and Management in Arts, Culture, Media and Entertainment','MSc Economics and Management of Government and International Organizations','MSc Economic and Social Sciences','MSc Politics and Policy Analysis','MSc Cyber Risk Strategy and Governance','MSc Transformative Sustainability'],
 career=jobs(93,"of master's graduates from 2021-22 had a job one year later",[],'unibocconi.it, Dec 2026'),
 aid=dict(s='Based on merit',t='Bocconi gives Graduate Merit Awards to the top applicants, international students included. There is no separate form, and you hear with your admission result.'),
 dates=dict(intake='September 2027',url='https://www.unibocconi.it/en/applying-bocconi/master-science-and-ma-programs/application-and-admissions/admissions',tz=IT,rounds=['2026-10-29 15:00','2027-01-26 15:00','2027-03-11 15:00','2027-04-29 15:00']))

S('texas-mccombs',short='Texas McCombs',site='https://www.mccombs.utexas.edu/',route='us-direct',main='mba',
 courses=[c('marketing','Marketing',4,'MS Marketing'),c('msba','Business Analytics',3,'MS Business Analytics and AI'),c('finance','Finance',2,'MS Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.51,m='median'),gmat=dict(r=[613,695]),work=dict(avg=6),engNote=TEST('McCombs'),note='Most students had a GRE total of 309 to 329. These are class numbers, not minimums.',src='McCombs class profile via Clear Admit, Dec 2026')),
  'MS Business Technology and AI','MS Technology Commercialization','Master in Professional Accounting (MPA)','Evening MBA','Weekend MBA, Dallas','Weekend MBA, Houston','Executive MBA','PhD'],
 career=jobs(87,'of job seekers in the Class of 2026 accepted a job within 3 months',[['Consulting','33%'],['Finance','21%'],['Technology','14%']],'mccombs.utexas.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='McCombs gives admission scholarships only for merit. Every full-time MBA applicant is considered, from any country.'),
 dates=dict(intake='Fall 2027',url='https://www.mccombs.utexas.edu/graduate/mba/full-time-mba/admissions/application-process/',rounds=['2026-10-15','2027-01-15','2027-04-01']))

LI=dict(ielts=6.5,hard=1,note='Leeds also needs at least 6.0 in each IELTS part.')
LM=dict(eng=LI,note='Leeds asks for a 2:1 degree. From India it usually asks for a First Class in a 3 or 4 year degree.',src='business.leeds.ac.uk, Dec 2026')
S('leeds-university-business-school',short='Leeds',site='https://business.leeds.ac.uk/',route='uk-rg',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'MSc Global Supply Chain Management'),c('marketing','Marketing',4,'MSc International Marketing Management'),c('finance','Finance',2,'MSc Finance and Investment'),
  c('msba','Business Analytics',3,'MSc Business Analytics and Decision Sciences'),c('management','Management',1,'MSc Management',LM),
  c('mba','MBA',0,'The Leeds MBA',dict(gmat=dict(min=555),eng=LI,work=dict(min=3),note='A GMAT is needed only if your degree is below a 2:1.',src='business.leeds.ac.uk, Dec 2026')),
  'MSc Accounting and Finance','MSc Banking and Finance','MSc Financial Risk Management','MSc Quantitative Finance','MSc Economics','MSc Economics and Finance','MSc AI for Business','MSc Management of Information Systems and Digital Innovation','MSc International Business','MSc Global Strategy and Innovation Management','MSc Strategic Management and Business Consulting','MSc Enterprise and Entrepreneurship','MSc Marketing Management with Advertising','MSc Consumer Analytics and Marketing Strategy','MA Corporate Communications, Marketing and Public Relations','MSc Human Resource Management','MSc Digital HR Management and Data Analytics','MSc Organizational Psychology and Business'],
 aid=dict(s='Automatic',t='Every Leeds MBA applicant, from the UK or abroad, is considered for its MBA scholarships through the application form and interview.'),
 dates=dict(intake='September 2027',url='https://courses.leeds.ac.uk/a992/full-time-mba',rounds=[('International students','2027-07-30')]))

S('university-of-st-gallen',short='St.Gallen',site='https://www.unisg.ch/en/',route='gen-pg',main='mbf',
 courses=[c('marketing','Marketing',4,'Master in Marketing Management'),
  c('mbf','Finance',2,'Master in Banking and Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(work=dict(min=3),workNote='The class average is 6 years.',note='St.Gallen asks for a GMAT, GRE or Executive Assessment, and proof of good English. It publishes no minimum score.',src='es.unisg.ch, Dec 2026')),
  'Strategy and International Management','General Management','Business Innovation','Accounting and Corporate Finance','Quantitative Economics and Finance','Economics','International Affairs and Governance','Management, Organization Studies and Cultural Theory','Computer Science','Law and Economics','CEMS Master in International Management','Executive MBA','PhD in Management'],
 facts='A GMAT or GRE is part of the selection for Banking and Finance and counts for 30% of it. St.Gallen sets no minimum score, and advises a C1 (advanced) level of English.',src='unisg.ch, Dec 2026',
 aid=dict(s='Several awards',t='The MBA has scholarships with their own rules, such as academic record, career or region. You ask for them in your MBA application. The university also has its own funds.',src='mba.unisg.ch and unisg.ch, Dec 2026'),
 dates=dict(intake='Autumn 2027',url='https://www.unisg.ch/en/studying/admission/application-deadlines/',roll=('Apply by 30 April','For the autumn start, St.Gallen takes Banking and Finance applications from 1 October to 30 April. Some other courses, such as Marketing Management, close on 31 March.')))

S('polimi-graduate-school-of-management',short='POLIMI',site='https://www.gsom.polimi.it/en/',route='gen-pg',main='mba',
 courses=[c('supply-chain','Supply Chain',5,'International Master in Digital Supply Chain Management'),c('marketing','Marketing',4,'International Master in Marketing Management'),c('management','Management',1,'Master in Strategic Management'),
  c('msba','Business Analytics',3,'Master in Data Science and AI for Business'),
  c('mba','MBA',0,'International Full-Time MBA',dict(work=dict(min=3),engNote='The school asks for an IELTS, TOEFL or similar certificate if you already have one. It gives no minimum score.',note='Shortlisted students take an interview and the school\'s own online test. It does not mention a GMAT.',src='gsom.polimi.it, Dec 2026')),
  c('finance','Finance',2,'International Master in Fintech, Finance and Digital Innovation'),
  'Master in Management, Finance and Tech','Master in Quantitative Finance','International Master in Financial Risk Management','Master in AI and Entrepreneurship','International Master in Management of AI for Digital Business Transformation','Master in International Business and Digital Transformation','Master in Product Management and UX Design','International Master in Innovation and Entrepreneurship','International Master in Project Management','International Master in Luxury Management','Master in Fashion Design Management','Master in Energy Management','International Master in Sustainability Management for Impact','International Master in Healthcare and Life Sciences Innovation','International Part-Time MBA','Executive MBA'],
 aid=dict(s='Apply early',t='The school gives partial awards, not full scholarships. You ask for them in your application. Early support goes to the first applicants, so apply early.'),
 dates=dict(intake='October 2027',url='https://www.gsom.polimi.it/en/course/international-full-time-mba',roll=('Open until full','The school takes applications all through the year and can close early when the class is full. It tells students from outside the EU to apply at least 3 months before the October start.')))

RE=dict(ielts=7,hard=1,note='Rotman also needs at least 6.5 in each IELTS part.')
S('toronto-rotman',short='Rotman',site='https://www.rotman.utoronto.ca/',route='gen-pg',main='mba',
 courses=[c('mma','Business Analytics',3,'Master of Management Analytics'),c('mfin','Finance',2,'Master of Finance'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa={'4':3,'src':'Rotman asks for a GPA of 3.0 or above'},gmat=dict(min=525),gmatOld=dict(min=550),eng=RE,work=dict(min=2),note='Rotman advises a GMAT of 525 or above, or a GRE total of 309 or above.',src='rotman.utoronto.ca, Dec 2026')),
  'Master of Management','Master of Financial Risk Management','One-Year MBA','Evening MBA','Executive MBA','Global Executive MBA for Healthcare and the Life Sciences','JD/MBA','MD/MBA','MBA and Master of Global Affairs','Rotman Commerce (undergraduate)','PhD'],
 career=jobs(92,'of the MBA Class of 2024 had a job within 6 months',[],'rotman.utoronto.ca, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://www.rotman.utoronto.ca/programs/mba-programs/full-time-mba/',rounds=['2026-09-16','2026-11-11','2027-01-13','2027-03-10','2027-05-05']))

PE=dict(ielts=7,toeflNew=4.5,hard=1,note='Purdue also needs 7.0 in each IELTS part.')
PF=dict(eng=PE,note='A GMAT or GRE is optional if your GPA is 3.0 or above out of 4.',src='business.purdue.edu, Dec 2026')
S('daniels-school-of-business-purdue-university',short='Purdue',site='https://business.purdue.edu/',route='us-direct',main='gscm',
 courses=[c('gscm','Supply Chain',5,'MS Global Supply Chain Management',dict(gmat=dict(min=585),eng=PE,note='The GMAT number is the score Purdue prefers.',src='business.purdue.edu, Dec 2026')),
  c('baim','Business Analytics',3,'MS Business Analytics and Information Management',PF),c('marketing','Marketing',4,'MS Marketing',PF),c('finance','Finance',2,'MS Finance',PF),
  'MS Accounting','MS Human Resource Management','Master of Business and Technology','Online MBA'],
 career=jobs(85,'of MS Global Supply Chain Management graduates from 2024-25 had a job within 6 months',[],'business.purdue.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Purdue gives merit scholarships to on-campus students. The admissions committee decides them.'),
 dates=dict(intake='August 2027',url='https://business.purdue.edu/graduate-programs/residential/ms-global-supply-chain-management/application.php',roll=('Apply by 1 April','For the August start, early applications close on 15 December and international applications close on 1 April.')))

EI={'4':3.2,'10':8,'100':60,'low':{'4':3,'10':7,'100':55,'t':'less for listed colleges'},'h10':', or 7.0 from colleges on Edinburgh\'s own list of Indian universities.','h100':', or 55% from colleges on Edinburgh\'s own list of Indian universities.','src':"Edinburgh's guide for a 2:1 from India"}
EE=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='Edinburgh also needs at least 6.0 in each IELTS part.')
S('university-of-edinburgh-business-school',short='Edinburgh',site='https://www.business-school.ed.ac.uk/',route='uk-rg',main='mba',
 courses=[c('marketing','Marketing',4,'MSc Marketing'),c('msba','Business Analytics',3,'MSc Business Analytics'),
  c('management','Management',1,'MSc Management',dict(gpa=EI,eng=EE,note='Edinburgh lists these marks for students from India.',src='business-school.ed.ac.uk and study.ed.ac.uk, Dec 2026')),
  c('finance','Finance',2,'MSc Finance and Investment'),
  c('mba','MBA',0,'Full-time MBA',dict(gpa=EI,gmat=dict(min=555),eng=EE,work=dict(min=3),workNote='It should be at managerial level.',note='A GMAT is needed only if your degree is below what Edinburgh asks for.',src='business-school.ed.ac.uk and study.ed.ac.uk, Dec 2026')),
  'MSc Accounting and Financial Management','MSc AI for Business','MSc Banking Innovation and Risk Analytics','MSc Climate Change Finance and Investment','MSc Entrepreneurship and Innovation','MSc Finance, Technology and Policy','MSc Global Strategy and Sustainability','MSc Human Resource Management','MSc International Human Resource Management','MSc Supply Chain Management','MSc by Research','Online MBA','Executive MBA','PhD'],
 career=jobs(91,'of full-time MBA students had a job within 6 months of graduating',[],'business-school.ed.ac.uk, Dec 2026'),
 aid=dict(s='After your offer',t='You can apply for an MBA scholarship once you have an offer of a place. Each one has its own rules and dates. Forms for the 2027 class are expected to open in January 2027.'),
 dates=dict(intake='September 2027',url='https://www.business-school.ed.ac.uk/mba/full-time/apply/application-deadlines',tz=UK,rounds=['2026-10-14 23:59','2026-11-25 23:59','2027-01-27 23:59','2027-03-03 23:59','2027-04-21 23:59','2027-06-09 23:59']))
