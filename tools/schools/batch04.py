# Batch 4: QS order 61-80. Facts read on the schools' own pages 23 Dec 2026.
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

S('georgetown-mcdonough',short='McDonough',site='https://msb.georgetown.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gpa=dict(avg4=3.3),gmat=dict(r=[555,682]),gmatOld=dict(r=[672,752]),eng=dict(ielts=7,toefl=100,hard=1,note=''),work=dict(avg=5),note='The GMAT ranges cover the middle 80% of the class. The average GRE total was 315.',src='msb.georgetown.edu, Dec 2026')),
  c('mim','Management',1,'Master in Management'),c('finance','Finance',2,'MS Finance'),c('msba','Business Analytics',3,'MS Business Analytics'),
  'MS Environment and Sustainability Management','MS Global Real Assets','MA International Business and Policy','Part-time MBA','Online MBA','Executive MBA'],
 career=dict(s='88% got offers',big='88%',t='of the MBA Class of 2026 had a job offer within 3 months',by=[['Finance','31%'],['Consulting','20%'],['Technology','14%']],src='msb.georgetown.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://msb.georgetown.edu/mba/application-components/',tz=ET,rounds=[('Early action','2026-09-09 23:59'),('Round 1','2026-10-01 23:59'),('Round 2, advised for international','2027-01-06 23:59'),('Round 3','2027-04-01 23:59')]))

UCD=dict(ielts=7,toeflNew=5,hard=1,note='UCD also needs at least 6.0 in each IELTS part.')
S('ucd-smurfit',short='Smurfit',site='https://www.smurfitschool.ie/',route='ie-pg',main='mim',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gmat=dict(min=565),eng=dict(ielts=7,toeflNew=5,hard=1,note='UCD also needs at least 6.5 in each IELTS part.'),work=dict(avg=9),note='The GMAT number is the score UCD prefers. A GRE or Executive Assessment also works.',src='smurfitschool.ie, Dec 2026')),
  c('mim','Management',1,'MSc in Management',dict(eng=UCD,note='UCD asks for a second-class honours degree or equal, in a subject other than business. A GMAT is generally not needed.',src='smurfitschool.ie, Dec 2026')),
  c('finance','Finance',2,'MSc in Finance',dict(eng=UCD,note='UCD asks for a 2:1 honours degree with strong maths, in business, engineering, maths or physics. It may ask you for a GMAT.',src='smurfitschool.ie, Dec 2026')),
  c('msba','Business Analytics',3,'MSc in Business Analytics'),c('marketing','Marketing',4,'MSc in Marketing'),
  c('supply-chain','Supply Chain',5,'MSc in Sustainable Supply Chain Management',dict(eng=UCD,note='UCD asks for a second-class honours degree or equal, in any subject.',src='smurfitschool.ie, Dec 2026')),
  'Master of Accounting','MSc in Accounting and Financial Management','MSc in Aviation Finance','MSc in Financial Data Science','MSc in Quantitative Finance','MSc in Sustainable Finance','MSc in Human Resource Management','MSc in Food Business Strategy','MSc in International Business','CEMS International Management','MSc in Management Consultancy','MSc in Project Management','MSc in Strategic Management','MSc in Digital Innovation','MSc in Digital Marketing','MSc in Marketing and Retail Innovation','MSc in Marketing Practice','MSc in Biotechnology and Business','MSc in Biotherapeutics and Business','MSc in International Law and Business'],
 aid=dict(s='Mostly automatic',t='UCD considers most admitted students for scholarships on its own, as long as they apply before the scholarship closing date. A few awards need their own form.'),
 dates=dict(intake='September 2027',url='https://www.smurfitschool.ie/admissions/masters/faqs/',roll=('Open, apply early','UCD sets no official deadline and looks at applications as they come in. Popular courses often fill up, so it is better to apply early.')))

S('wisconsin-school-of-business',short='Wisconsin',site='https://business.wisc.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.42),gmatOld=dict(r=[630,700]),eng=dict(ielts=7,toefl=92,toeflNew=5,hard=1,note=''),work=dict(min=2),workNote='The class average is 4 years.',note='The GMAT range covers the middle 80% of the class. A GMAT or GRE is needed unless Wisconsin gives you a waiver.',src='business.wisc.edu, Dec 2026')),
  c('finance','Finance',2,'MS Finance, Investment, and Banking'),c('msba','Business Analytics',3,'MS Business Analytics'),c('supply-chain','Supply Chain',5,'MS Supply Chain Management'),
  'MS Accounting and Business Analysis','MS Real Estate','MS Financial Management and Accounting','MS Financial Economics','Global Real Estate Master','MS Data, Insights, and Analytics (online)','Professional MBA','Executive MBA'],
 career=dict(s='84% got offers',big='84%',t='of MBA graduates had a job offer within 3 months',by=[['Finance','25%'],['Technology','13%'],['Consumer goods','13%']],src='business.wisc.edu, Dec 2026'),
 aid=dict(s='Apply by 7 Jan',t='Every MBA applicant is considered for a scholarship. Wisconsin gives priority to those who apply by 7 January 2027.'),
 dates=dict(intake='Fall 2027',url='https://business.wisc.edu/graduate/mba/full-time/admissions/',rounds=[('Early decision','2026-09-04'),('Round 1','2026-10-12'),('Round 2','2027-01-07'),('Round 3','2027-03-25'),('Round 4','2027-05-25')]))

S('king-s-college-london',short="King's",site='https://www.kcl.ac.uk/business',route='uk-rg',main='management',
 courses=[c('management','Management',1,'International Management MSc',dict(gmat=dict(min=615),gmatOld=dict(min=670),eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note="King's also needs at least 6.5 in reading and writing, and 6.0 in listening and speaking."),note="King's asks for a high 2:1 degree, which means 65% or more in the UK. A GMAT or GRE is not a must, and these are the scores it looks for if you send one. For the GRE that is a total of 324.",src='kcl.ac.uk, Dec 2026')),
  'International Marketing MSc','Digital Marketing MSc','Accounting, Accountability and Financial Management MSc','Banking and Finance MSc','Economics and Finance MSc','Finance (Asset Pricing) MSc','Finance (Corporate Finance) MSc','Finance Analytics MSc','Human Resource Management and Organisational Analysis MSc','Management and Technological Change MSc','MedTech Innovation and Entrepreneurship MSc','Public Policy and Management MSc','Strategic Entrepreneurship and Innovation MSc','Sustainable Finance and Reporting MSc','Executive MBA'],
 dates=dict(intake='September 2027',url='https://www.kcl.ac.uk/study/postgraduate-taught/courses/international-management-msc',tz='Europe/London',rounds=[('First deadline','2027-03-09 23:59'),('Last date for international','2027-07-25 23:59'),('Last date for UK students','2027-08-25 23:59')]))

S('carlson-school-of-management',short='Carlson',site='https://carlsonschool.umn.edu/',route='us-direct',main='marketing',
 courses=[c('marketing','Marketing',4,'Master of Marketing',dict(eng=dict(ielts=6.5,toefl=79,toeflNew=4.5,hard=1,note='Carlson also needs at least 6.5 in IELTS reading and writing.'),note='A GMAT or GRE is optional. You need a degree equal to a 4-year US one and at least one college course in statistics.',src='carlsonschool.umn.edu, Dec 2026')),
  'Full-Time MBA','MS Supply Chain Management','MS Business Analytics and AI','MS Finance','Master of Accountancy','Master of Applied Business Analytics','Master of Business Taxation','MA Human Resources and Industrial Relations','Online MBA','Executive MBA'],
 career=dict(s='67% got jobs',big='67%',t='of 2025 Master of Marketing graduates took a job offer within 6 months',by=[],src='carlsonschool.umn.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Carlson gives scholarships for the Master of Marketing based on merit.'),
 dates=dict(intake='Fall 2027',url='https://carlsonschool.umn.edu/graduate/masters/marketing/admissions/international-applicants',rounds=[('Round 1','2026-12-01'),('Round 2','2027-02-01'),('Round 3, last for international','2027-04-01'),('Round 4, US only','2027-06-01'),('Round 5, US only','2027-07-01')]))

BE=dict(ielts=6.5,hard=1,note='Birmingham also needs at least 6.0 in each IELTS part.')
BN='Birmingham asks for a UK 2:1 degree or equal. From India it normally expects about 55% to 60% or higher, depending on your university.'
S('birmingham-business-school',short='Birmingham',site='https://www.birmingham.ac.uk/schools/business',route='uk-rg',main='management',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(eng=BE,work=dict(min=3),note=BN+' A GMAT is not needed.',src='birmingham.ac.uk, Dec 2026')),
  c('management','Management',1,'Management MSc',dict(eng=BE,note=BN,src='birmingham.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3,'Business Analytics MSc'),c('marketing','Marketing',4),c('supply-chain','Supply Chain',5,'Supply Chain Management MSc'),
  'International Business MSc','AI in Management MSc','Human Resource Management MSc','Economics MSc','Sustainable Innovation and Entrepreneurship MSc'],
 aid=dict(s='One for India',t="Birmingham has a Chancellor's Scholarship for students from India who start a full-time master's in September 2027. The last date is 31 May 2027. MBA applicants get a scholarship form with their interview invitation."),
 dates=dict(intake='September 2027',url='https://www.birmingham.ac.uk/study/postgraduate/taught/apply',rounds=[('If you apply from outside the UK','2027-07-02'),('If you live in the UK','2027-08-27')]))

S('unsw-agsm',short='AGSM',site='https://www.unsw.edu.au/business/our-schools/agsm',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'AGSM Full-Time MBA',dict(work=dict(min=2),engNote=TEST('UNSW'),note='AGSM asks for strong marks from a top-ranked university, or a strong GMAT or GRE score. It gives no minimum.',src='unsw.edu.au, Dec 2026')),
  'MBA (Executive)','MBAX (online)','Graduate Diploma','Graduate Certificate'],
 aid=dict(s='Some cover it all',t='UNSW has part and full scholarships for the full-time MBA, and help with housing for some students.'),
 dates=dict(intake='May 2027',url='https://www.unsw.edu.au/business/our-schools/agsm/learn-with-us/agsm-programs/how-to-apply',rounds=[('Round 5','2026-10-01'),('Round 6, advised for international','2026-11-01'),('Round 7','2026-12-01'),('Round 8, last from abroad','2027-02-01'),('Round 9, Australians only','2027-03-01')]))

S('michigan-state-eli-broad',short='Broad',site='https://broad.msu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.4),gmat=dict(avg=604),work=dict(min=2),workNote='The class average is 4 years.',engNote='Broad takes IELTS, TOEFL, PTE or Duolingo. Ask us for the exact score.',note='These are class averages, not minimums. The average GRE total was 316. A GMAT or GRE is optional for many applicants.',src='broad.msu.edu, Dec 2026')),
  c('marketing','Marketing',4,'MS Marketing Research and Analytics'),
  'MS Finance','MS Business Data Science and Analytics','MS Supply Chain Management','MS Accounting','MS Accounting and Data Analytics','MS Professional Accounting and Analytics','MS Financial Planning and Wealth Management','MS Financial Technology and Artificial Intelligence','MS Healthcare Management','MS Management, Strategy and Leadership','Professional Online MBA','Executive MBA'],
 aid=dict(s='Automatic',t='Broad considers every MBA applicant for scholarships and graduate assistant jobs. Over 80% of students get some support.'),
 dates=dict(intake='Fall 2027',url='https://broad.msu.edu/masters/mba/admissions/',rounds=['2026-10-12','2027-01-11',('Round 3, last for international','2027-02-15'),('Round 4, US only','2027-04-05')]))

UBE=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='')
UBD=[('Early bird','2026-08-04'),('Round 1','2026-10-06'),('Round 2, best for international','2027-01-08'),('Round 3, last for international','2027-03-02'),('Final round, Canadians only','2027-05-04')]
UBT=dict(gmat=dict(min=515),gmatOld=dict(min=550),greV=dict(min=155),greQ=dict(min=155),eng=UBE)
UBN="UBC asks for a B+ average and at least these test scores, in a GMAT or a GRE. To stand out it advises a GMAT of 605 or more."
UBX=['MSc Business Administration','PhD Business Administration']
S('ubc-sauder',short='UBC Sauder',site='https://www.sauder.ubc.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'UBC MBA',dict(**UBT,work=dict(min=2),workNote='UBC says 3 to 5 years makes you stronger.',note=UBN,src='sauder.ubc.ca, Dec 2026')),
  c('msba','Business Analytics',3,'Master of Business Analytics',dict(**UBT,note=UBN+' Maths and coding skills help too.',src='sauder.ubc.ca, Dec 2026')),
  'Master of Management','Professional MBA','International MBA','MBA and Business Analytics','MBA and Law']+UBX,
 aid=dict(s='Automatic',t='UBC considers every MBA applicant for its entrance scholarships. The top ones go to the earliest applicants.'),
 dates=dict(intake='2027',url='https://www.sauder.ubc.ca/ubc-mba/application-process/ftmba-how-apply-application-deadlines',rounds=UBD))
S('british-columbia-sauder',short='UBC Sauder',site='https://www.sauder.ubc.ca/',route='gen-pg',main='mim',
 courses=[c('mim','Management',1,'UBC Master of Management',dict(**UBT,workNote='You should have no more than 2 years of full-time work. None is fine too.',note=UBN+' The course is for graduates in subjects other than business.',src='sauder.ubc.ca, Dec 2026')),
  'UBC MBA','Master of Business Analytics','Professional MBA','International MBA']+UBX,
 career=jobs(76,'of the Master of Management Class of 2023 had a job within 3 months',[],'sauder.ubc.ca, Dec 2026'),
 dates=dict(intake='August 2027',url='https://www.sauder.ubc.ca/master-management/application-process/mm-application-deadlines',rounds=UBD))

FE=dict(ielts=6.5,toefl=80,toeflNew=4.5,hard=1,note='')
S('florida-international-university',short='FIU Business',site='https://business.fiu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time International MBA',dict(eng=FE,note='FIU asks for at least 3.0 out of 4 in your degree. With less than 2 years of work you also need a GMAT of 500 or a GRE total of 304. FIU does not say if that is the new or the older GMAT.',src='business.fiu.edu, Dec 2026')),
  c('finance','Finance',2,'MS Finance'),c('msba','Business Analytics',3),
  c('marketing','Marketing',4,'MS Marketing',dict(eng=FE,note='FIU asks for at least 3.0 out of 4 in your last years of college, plus 3 years of work or a GMAT of 500.',src='business.fiu.edu, Dec 2026')),
  c('supply-chain','Supply Chain',5,'MS Logistics and Supply Chain Management',dict(eng=FE,note='FIU asks for at least 3.0 out of 4 in your last years of college, plus 2 years of work or a GMAT of 500.',src='business.fiu.edu, Dec 2026')),
  'Healthcare MBA','MBA in Cybersecurity Risk Management','Professional MBA','Executive MBA','Master of Accounting','Master of International Business','MS Health Informatics and Analytics','MS Human Resource Management','MS Information Systems','MS International Real Estate'],
 dates=dict(intake='August 2027',url='https://business.fiu.edu/academics/graduate/international-mba/application-requirements/',rounds=[('Applications close','2027-06-01')]))

S('boston-questrom',short='Questrom',site='https://www.bu.edu/questrom/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.4),gmat=dict(r=[574,652]),greQ=dict(avg=158),eng=dict(ielts=6.5,toefl=90,hard=1,note='Questrom needs 6.5 in each IELTS part.'),work=dict(avg=5),note='The GMAT range covers the middle 80% of the class. The average GRE total was 313.',src='bu.edu, Dec 2026')),
  c('mim','Management',1,'MS in Management'),c('finance','Finance',2,'MS in Finance'),c('msba','Business Analytics',3,'MS in Business Analytics'),
  'MS in Mathematical Finance and Financial Technology','Health Sector MBA','Social Impact MBA','MBA and MS in Digital Technology','Part-Time MBA','Online MBA'],
 career=jobs(85,'of full-time MBA graduates looking for work took a job offer within 3 months',[],'bu.edu, Dec 2026'),
 aid=dict(s='92% got one',t='Every admitted MBA student is considered for merit awards, with no extra form. In the Fall 2026 class, 92% got one.'),
 dates=dict(intake='Fall 2027',url='https://www.bu.edu/questrom/graduate-programs/mba-programs/full-time-mba/admissions/',rounds=['2026-10-07','2027-01-11','2027-03-03']))

SE=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='Schulich also needs at least 6.5 in each IELTS part.')
S('york-schulich',short='Schulich',site='https://schulich.yorku.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=SE,work=dict(min=2),note='Schulich asks for a B average in your last 2 years of college. You also need a GMAT or GRE, and it gives no minimum score.',src='schulich.yorku.ca, Dec 2026')),
  c('marketing','Marketing',4,'Master of Marketing'),
  c('supply-chain','Supply Chain',5,'Master of Supply Chain Management',dict(eng=SE,workNote='Work is not a must, but it helps.',note='Schulich asks for a B+ average in your last 2 years of college. A GMAT or GRE is not needed.',src='schulich.yorku.ca, Dec 2026')),
  'Tech MBA','Master of Business Analytics','Master of Finance','Master of Management','Master of Accounting','Master of Artificial Intelligence','Master of Health Industry Administration','Master of Real Estate and Infrastructure','MBA and Law','Kellogg-Schulich Executive MBA','PhD'],
 aid=dict(s='Apply by round 2',t='Schulich tells students from abroad to apply by round 2, because most scholarship money is given out by then.'),
 dates=dict(intake='September 2027',url='https://schulich.yorku.ca/admissions/admissions-requirements/mba/',rounds=['2026-10-21',('Round 2, advised for international','2027-01-20'),('Round 3, last for international','2027-03-03'),('Round 4, Canadians only','2027-05-26')]))

S('washington-olin',short='WashU Olin',site='https://olin.washu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=90,toeflNew=5,hard=1,note=''),note='A GMAT or GRE is advised, not a must. Olin has not shared scores for its newest class.',src='olin.washu.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance'),c('msba','Business Analytics',3,'MS in Business Analytics'),c('supply-chain','Supply Chain',5,'MS in Supply Chain Management'),
  'MS in AI for Business','MS in Marketing and Consumer Insights','MS in Wealth Management','MS in the Business of Sports','Master of Accounting','Professional MBA','Online MBA','Executive MBA'],
 career=jobs(81,'of full-time MBA graduates had a job within 3 months',[['Technology','29%'],['Consulting','24%'],['Manufacturing','11%']],'olin.washu.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://olin.washu.edu/programs/mbas/full-time-mba/apply.php',tz='America/Chicago',rounds=['2026-10-08 23:59','2027-01-07 23:59','2027-02-25 23:59','2027-04-15 23:59']))

S('smu-school-of-information-systems',short='SMU Computing',site='https://computing.smu.edu.sg/',route='gen-pg',main='msba',
 courses=[c('msba','Business Analytics',3,'Master of IT in Business',dict(eng=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note=''),work=dict(avg=4),note="You need a GMAT, a GRE or SMU's own test. The class average GMAT was 625, but SMU does not say if that is the new or the older test.",src='masters.smu.edu.sg, Dec 2026'))],
 aid=dict(s='Open to all',t='The MITB Excellence Scholarship is open to students from any country.',src='masters.smu.edu.sg, Dec 2026'),
 dates=dict(intake='August 2027',url='https://masters.smu.edu.sg/programme/master-of-it-in-business',rounds=[('Applications close','2027-05-31')]))

IV='Ivey takes a GMAT, GRE or Executive Assessment, and gives no minimum score. It looks mostly at your marks from the last 2 years of college.'
S('western-ivey',short='Ivey',site='https://www.ivey.uwo.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Ivey MBA',dict(eng=dict(ielts=7,toefl=100,toeflNew=4.5,hard=1,note='Ivey needs 7.0 in each IELTS part too.'),work=dict(min=2),note=IV,src='ivey.uwo.ca, Dec 2026')),
  c('mim','Management',1,'MSc in Management',dict(eng=dict(ielts=7,toefl=100,toeflNew=4.5,hard=1,note=''),note='Ivey may ask for a GMAT or GRE if you studied no maths or business subjects.',src='ivey.uwo.ca, Dec 2026')),
  'MSc in Business Analytics','MSc in Digital Management','MSc in International Business','CEMS International Management','Accelerated MBA','Executive MBA','MBA and Law','PhD'],
 career=dict(s='89% got offers',big='89%',t='of job seekers in the MBA Class of 2025 had an offer within 6 months',by=[],src='ivey.uwo.ca, Dec 2026'),
 aid=dict(s='About 80% get one',t='About 80% of new Ivey MBA students get a scholarship. You ask for it in the scholarship part of the application form.'),
 dates=dict(intake='January 2028',url='https://www.ivey.uwo.ca/mba/admissions/application-process/',rounds=['2027-01-25','2027-04-19',('Round 3, advised for international','2027-07-12'),'2027-09-13','2027-11-01']))

ME=dict(ielts=6.5,hard=1,note='Macquarie also needs at least 6.0 in each IELTS part.')
S('macquarie-business-school-mqbs',short='Macquarie',site='https://www.mq.edu.au/macquarie-business-school',route='gen-pg',main='management',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(work=dict(min=3),engNote=TEST('Macquarie'),note='Macquarie asks for an Australian average of 65 or equal in your degree. If yours is only 60, you also need a GMAT of 650. It does not say if that is the new or the older test.',src='mq.edu.au, Dec 2026')),
  c('management','Management',1,'Master of Management',dict(eng=ME,note='Macquarie asks for an Australian average of 65 or equal in your degree. If yours is only 60, you also need a GMAT of 600. It does not say if that is the new or the older test.',src='mq.edu.au, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3,'Master of Business Analytics'),c('marketing','Marketing',4,'Master of Marketing'),
  'Master of Applied Finance','Master of Banking and Finance','Master of Commerce','Master of International Business','Master of Accounting','Master of Professional Accounting','Master of Applied Economics','Master of Actuarial Practice'],
 dates=dict(intake='July 2027',url='https://www.mq.edu.au/study/find-a-course/courses/master-of-management/',roll=('Ask us for the date','Macquarie does not show a closing date on its course page. Classes start on 22 February 2027 and 26 July 2027, so apply well before.')))

UE=dict(ielts=6.5,toefl=79,toeflNew=4,hard=1,note='UTS also needs 6.0 in IELTS writing.')
S('uts-business-school-university-of-technology-sydney',short='UTS',site='https://www.uts.edu.au/',route='gen-pg',main='supply-chain',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(engNote=TEST('UTS'),note='UTS asks for a grade average of 5.25 out of 7, or a passed degree plus 4 years of work or a GMAT of 550.',src='uts.edu.au, Dec 2026')),
  c('management','Management',1,'Master of Management',dict(eng=UE,note="UTS asks for a bachelor's degree, equal to an Australian one.",src='uts.edu.au, Dec 2026')),
  c('finance','Finance',2,'Master of Finance'),c('msba','Business Analytics',3,'Master of Business Analytics'),c('marketing','Marketing',4,'Master of Marketing'),
  c('supply-chain','Supply Chain',5,'Master of Strategic Supply Chain Management',dict(eng=UE,note="UTS asks for a bachelor's degree, equal to an Australian one.",src='uts.edu.au, Dec 2026')),
  'Master of Human Resource Management','Master of Professional Accounting','Master of Event Management','Master of Sport Management','Master of Social Impact and Not-for-Profit Management'],
 dates=dict(intake='July 2027',url='https://www.uts.edu.au/for-students/admissions-entry/application-dates',rounds=[('If you apply from abroad','2027-04-30'),('If you live in Australia','2027-05-31')]))

S('singapore-management-university',short='SMU',site='https://business.smu.edu.sg/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'SMU MBA',dict(work=dict(min=2),workNote='Most students have 5 to 6 years.',engNote=TEST('SMU'),note='You need a GMAT or GRE. SMU gives no minimum score.',src='masters.smu.edu.sg, Dec 2026')),
  c('finance','Finance',2,'MSc in Applied Finance'),
  'MSc in Management','MSc in Quantitative Finance','MSc in Wealth Management','MSc in Entrepreneurship and Innovation','MSc in Business Artificial Intelligence','MSc in Accounting','MSc in Economics','MSc in Financial Economics','Master of Professional Accounting','Master of Data Science in Economics','Master of IT in Business','Master of Sustainability','Executive MBA'],
 aid=dict(s='Apply early',t='SMU says scholarships may be limited by its third deadline, so it is better to apply in an earlier one.',src='masters.smu.edu.sg, Dec 2026'),
 dates=dict(intake='August 2027',url='https://masters.smu.edu.sg/programme/master-of-business-administration',rounds=['2026-11-30','2027-02-28',('Final round','2027-05-30')]))

S('ut-dallas-naveen',short='UT Dallas',site='https://jindal.utdallas.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.6),work=dict(min=2),workNote='The class average is 5 years.',engNote=TEST('UT Dallas'),note='You need a GMAT or GRE unless UT Dallas gives you a waiver. It publishes no average score.',src='mba.utdallas.edu, Dec 2026')),
  c('management','Management',1),c('finance','Finance',2,'MS in Finance'),c('msba','Business Analytics',3,'MS in Business Analytics and Artificial Intelligence'),
  c('supply-chain','Supply Chain',5,'MS in Supply Chain Management',dict(eng=dict(ielts=6.5,toefl=80,hard=1,note=''),note='A GMAT or GRE is optional for this course.',src='jindal.utdallas.edu, Dec 2026')),
  'MS in Marketing','MS in Accounting and Analytics','MS in Energy Management','MS in Financial Technology and Analytics','MS in Healthcare Leadership and Management','MS in Information Technology and Management','MS in Innovation and Entrepreneurship','MS in International Management Studies','MS in Management Science','MS in Systems Engineering and Management'],
 aid=dict(s='All MBA students',t='UT Dallas says every student in its full-time MBA group gets a scholarship based on merit. You need a GMAT or GRE score to be considered.',src='mba.utdallas.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://mba.utdallas.edu/admissions/full-time-mba/',rounds=['2026-10-15','2027-01-08','2027-03-01','2027-05-01']))
