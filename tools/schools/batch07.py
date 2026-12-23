# Batch 7: QS order 121-140. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)

SW=dict(gpa={'4':2.67,'10':6.1,'100':55,'h10':': at least 6.1.','h100':': at least 55%.','src':"Swansea's guide for a 2:2 from India"},eng=dict(ielts=6,hard=1,note='Swansea also needs at least 5.5 in each IELTS part.'),note='Swansea asks for a 2:2 honours degree.',src='swansea.ac.uk, Dec 2026')
S('school-of-business-and-economics-swansea-university',short='Swansea',site='https://www.swansea.ac.uk/',route='uk-direct',main='supply-chain',
 courses=[c('management','Management',1),c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Management (Operations and Supply Management) MSc',SW),
  'Management (International Management) MSc','Project Management MSc'],
 career=dict(s='94% placed',big='94%',t='of all Swansea graduates were in work, study or other activity, in the 2026 national survey',by=[],src='swansea.ac.uk, Dec 2026'),
 aid=dict(s='Automatic',t='Swansea has a Thrive Bursary for eligible students from India. You do not have to apply for it.'),
 dates=dict(intake='September 2027',url='https://www.swansea.ac.uk/admissions/application-deadlines/',rounds=[('If you apply from outside the UK','2027-07-28')]))

CO=dict(ielts=7,toefl=90,toeflNew=4.5,hard=1,note='Concordia also needs at least 6.5 in each IELTS part, or 20 in each TOEFL part.')
S('concordia-john-molson',short='John Molson',site='https://www.concordia.ca/jmsb.html',route='gen-pg',main='supply-chain',
 courses=[c('mba','MBA',0,'John Molson MBA',dict(eng=CO,work=dict(min=2),workNote='The average is almost 6 years. Internships and part-time work do not count.',note='Concordia asks for a B average. You need a GMAT, and most who get in score above the 49th percentile.',src='concordia.ca, Dec 2026')),
  c('management','Management',1),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Master of Supply Chain Management',dict(eng=CO,note='Concordia asks for a B average, and matches it to the marks on your own transcript.',src='concordia.ca, Dec 2026')),
  'MBA in Investment Management','Executive MBA'],
 dates=dict(intake='September 2027',url='https://www.concordia.ca/jmsb/programs/graduate/master-supply-chain-management/admissions/application-process.html',rounds=[('Supply Chain Management','2027-02-01'),('MBA, for international','2027-03-01')]))

S('north-carolina-state-jenkins',short='NC State',site='https://poole.ncsu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=80,toeflNew=4,hard=1,note='NC State needs 6.5 in each IELTS part too, or 18 in each TOEFL part.'),work=dict(avg=2.3),workNote='Work experience is advised, but not a must.',note='NC State does not ask for a GMAT or GRE. With a 3-year degree you need a course-by-course check of your marks, for example from WES.',src='mba.ncsu.edu, Dec 2026')),
  c('management','Management',1),
  'Master of Accounting','Master of Management, Marketing Analytics','Master of Management, Risk and Analytics',"Master's in Economics",'Professional Online MBA'],
 dates=dict(intake='Fall 2028',url='https://mba.ncsu.edu/admissions-process/application-deadlines/',roll=('2027 is closed','NC State has closed the fall 2027 full-time MBA for students from abroad. You can plan for fall 2028. Those applications open in late spring 2027.')))

GE=dict(ielts=6.5,hard=1,note='Glasgow also needs at least 6.0 in each IELTS part.')
S('glasgow-adam-smith',short='Glasgow',site='https://www.gla.ac.uk/schools/business/',route='uk-rg',main='management',
 courses=[c('mba','MBA',0,'Glasgow MBA',dict(eng=GE,work=dict(min=3),note='Glasgow asks for an honours degree in any subject. The MBA closes on 31 July 2027.',src='gla.ac.uk, Dec 2026')),
  c('management','Management',1,'Management MSc',dict(eng=GE,note='Glasgow asks for a 2:1 honours degree in any subject.',src='gla.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  'International Business MSc','Corporate Finance and Banking MSc'],
 aid=dict(s='One for India',t='Glasgow has a World Changers India Excellence Award for very high marks, typically 85% and above. You need an offer first. Apply by 31 March 2027, 11:45 am UK time.'),
 dates=dict(intake='September 2027',url='https://www.gla.ac.uk/postgraduate/taught/managementmsc/',rounds=['2026-11-05','2026-12-17','2027-02-04','2027-03-25','2027-05-13','2027-07-08']))

SI=dict(engNote='Simon has a preferred English score but does not show the number, so ask us.',note='You do not need a GMAT or GRE.',src='simon.rochester.edu, Dec 2026')
S('rochester-simon',short='Simon',site='https://simon.rochester.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.3),gmat=dict(avg=625),gmatOld=dict(avg=675),work=dict(r=[1.6,8.7]),workNote='The class average is 5.2 years.',note='These numbers are for the Class of 2027. Simon also takes the GRE. The MBA closes on 15 February and 31 March for rounds 3 and 4.',src='simon.rochester.edu, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3,'MS in Business Analytics',SI),c('marketing','Marketing',4,'MS in Marketing Analytics',SI),
  'MS in AI in Business','MS in Management'],
 career=jobs(88,'of MBA job seekers in the Class of 2025 took a job within 3 months',[['Finance','37%'],['Marketing and sales','24%'],['Consulting','15%']],'simon.rochester.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://simon.rochester.edu/programs/full-time-ms/admissions',rounds=['2026-10-15','2027-01-05','2027-03-01','2027-05-01']))

KG={'100':55,'h100':': at least 55%.','src':"Kent's guide for India"}
S('kent-business-school',short='Kent',site='https://www.kent.ac.uk/kent-business-school',route='uk-direct',main='supply-chain',
 courses=[c('mba','MBA',0,'Kent MBA',dict(gpa=KG,eng=dict(ielts=6.5,hard=1,note='Kent also needs at least 5.5 in each IELTS part.'),work=dict(min=3),workNote='It should be work where you led people or projects.',src='kent.ac.uk, Dec 2026')),
  c('management','Management',1),c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Global Logistics and Supply Chain Management MSc',dict(gpa=KG,eng=dict(ielts=6,hard=1,note='Kent also needs at least 5.5 in each IELTS part.'),note='Kent asks for a 2:2 honours degree. You may not need an English test if your degree was fully in English and is recent.',src='kent.ac.uk, Dec 2026')),
  'International Business MSc'],
 aid=dict(s='Automatic',t='Kent International Scholarships are taken off your fees without a separate form.'),
 dates=dict(intake='September 2027',url='https://www.kent.ac.uk/courses/postgraduate/291/kent-mba',roll=('Apply before 31 July','Kent looks at MBA applications after 31 July only if places are left. It shows no closing date for its other business courses, so apply early.')))

S('wollongong-sydney',short='Wollongong',site='https://www.uow.edu.au/',route='gen-pg',main='supply-chain',
 courses=[c('mba','MBA',0),
  c('supply-chain','Supply Chain',5,'Master of Supply Chain Management',dict(eng=dict(ielts=6.5,hard=1,note='Wollongong also needs at least 6.0 in each IELTS part.'),note='You need a degree in business, engineering, maths or IT, with an average equal to 50% in Australia. Other degrees can count with a lot of work experience.',src='uow.edu.au, Dec 2026')),
  'Master of International Business'],
 dates=dict(intake='August 2027',url='https://www.uow.edu.au/study/international/apply/',roll=('4 months before','Wollongong advises students from abroad to apply at least 4 months before classes start. In 2027 they start on 8 February, 17 May and 23 August.')))

S('thunderbird-school-of-global-management-at-asu',short='Thunderbird',site='https://thunderbird.asu.edu/',route='us-direct',main='management',
 courses=[c('management','Management',1,'Master of Global Management',dict(engNote='You do not need a test if your transcript or a letter shows that you studied in English. Ask us for the exact score.',workNote='No work experience is needed. International experience counts.',note='You need a bachelor\'s degree and an interview. No GMAT or GRE is listed as a must.',src='thunderbird.asu.edu, Dec 2026')),
  'Master of Leadership and Management (online)','Executive Master of Global Management'],
 career=jobs(86,'of graduates of this course had a job within 6 months',[],'thunderbird.asu.edu, Dec 2026'),
 aid=dict(s='Most get some',t='Thunderbird says more than 96% of students on this course get financial help. You ask for it inside the application.'),
 dates=dict(intake='August 2027',url='https://thunderbird.asu.edu/degree/graduate/master-global-management',rounds=[('Early','2026-10-30'),('Round 1','2026-11-30'),('Round 2','2027-01-30'),('Round 3, last for international','2027-03-30'),('Final, US only','2027-06-30')]))

NE='Notre Dame takes IELTS, TOEFL, PTE and Duolingo, and gives no minimum score.'
S('notre-dame-mendoza',short='Mendoza',site='https://mendoza.nd.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Notre Dame MBA',dict(engNote=NE,note='You need a GMAT or GRE from the last 5 years, and some waivers are given. If you already have an MBA, you cannot apply.',src='mendoza.nd.edu, Dec 2026')),
  c('management','Management',1,'Master of Science in Management',dict(engNote=NE,note='With a degree from outside the US you need a GMAT or a waiver. You must finish a statistics course before you start.',src='mendoza.nd.edu, Dec 2026')),
  c('msba','Business Analytics',3),'MS in Finance'],
 career=offers(2024,74,[['Finance','39%'],['Consulting','30%'],['Marketing and sales','14%']],'mendoza.nd.edu, employment report 2024'),
 dates=dict(intake='Fall 2027',url='https://mendoza.nd.edu/graduate/notre-dame-mba/apply',rounds=[('Early','2026-09-10'),('Round 1','2026-10-20'),('Round 2, advised for international','2027-01-07'),('Round 3','2027-03-17')]))

S('vanderbilt-owen',short='Owen',site='https://business.vanderbilt.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Vanderbilt MBA',dict(gpa=dict(avg4=3.5,m='median'),gmat=dict(r=[637,707]),greV=dict(r=[152,162]),greQ=dict(r=[152,168]),work=dict(r=[3,10]),workNote='The class average is 6 years.',engNote='Vanderbilt takes IELTS, TOEFL and Duolingo, and gives no minimum score.',note='The ranges cover the middle 80% of the Class of 2028. The average GMAT was 666. A 3-year Indian degree needs a WES check, plus a CA or at least 1 year of MCom.',src='business.vanderbilt.edu, Dec 2026')),
  c('finance','Finance',2,'MS Finance'),
  c('marketing','Marketing',4,'MS Marketing',dict(engNote='Ask us which English test and score you need.',note='This course has a closing date on the 5th of every month. The last one for students from abroad is 5 April 2027.',src='business.vanderbilt.edu, Dec 2026')),
  'Master of Management'],
 career=dict(s='85% got offers',big='85%',t='of the MBA Class of 2026 had a job offer within 90 days',by=[['Consulting','32%'],['Finance','20%'],['Operations','14%']],src='business.vanderbilt.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Vanderbilt gives scholarships based on merit. They are not promised from one year to the next.'),
 dates=dict(intake='Fall 2027',url='https://business.vanderbilt.edu/mba/admissions/',rounds=['2026-10-01','2027-01-06','2027-03-10',('Last date for international','2027-04-05'),('Round 4, US only','2027-05-05')]))

SO=dict(ielts=6.5,hard=1,note='Southampton also needs at least 6.0 in each IELTS part.')
SG={'100':65,'low':{'100':55,'t':'less for some colleges'},'h100':': 55%, 60% or 65%, depending on which of its 3 lists your university is on.','src':"Southampton's guide for a 2:2 from India"}
S('southampton-business-school',short='Southampton',site='https://www.southampton.ac.uk/business-school',route='uk-rg',main='supply-chain',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(gpa=SG,eng=SO,work=dict(min=3),workNote='It must be work where you supervised or managed people.',note='Southampton asks for a 2:2 honours degree. The MBA closes earlier, on 4 August 2027.',src='southampton.ac.uk, Dec 2026')),
  c('management','Management',1),c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Strategic Operations and Supply Chain Management MSc',dict(gpa=SG,eng=SO,note='Southampton asks for a 2:2 honours degree. It does not take language, art, design or vocational degrees for this course.',src='southampton.ac.uk, Dec 2026')),
  'International Management MSc'],
 aid=dict(s='For new students',t='The business school has 75th Anniversary Excellence Scholarships for new students from abroad on a full-time, 1-year course.'),
 dates=dict(intake='September 2027',url='https://www.southampton.ac.uk/courses/strategic-operations-supply-chain-management-masters-msc',tz='Europe/London',rounds=[('If you apply from outside the UK','2027-08-18 12:00'),('If you live in the UK','2027-09-01 12:00')]))

S('the-university-of-liverpool-management-school',short='Liverpool',site='https://www.liverpool.ac.uk/management/',route='uk-rg',main='marketing',
 courses=[c('marketing','Marketing',4,'Marketing MSc',dict(eng=dict(ielts=6.5,hard=1,note='Liverpool also needs at least 6.0 in each IELTS part.'),note='Liverpool asks for a 2:2 honours degree in any subject except marketing.',src='liverpool.ac.uk, Dec 2026')),
  'Digital Marketing and Analytics MSc','International Business MSc','Master in Management'],
 aid=dict(s='Two for India',t='Liverpool has Attainment and Achievement scholarships for students from India. The Attainment one needs no form. Its page still shows 2026/27, so ask us about 2027.'),
 dates=dict(intake='September 2027',url='https://www.liverpool.ac.uk/courses/marketing-msc',rounds=[('If you apply from outside the UK','2027-08-23'),('If you live in the UK','2027-09-17')]))

S('university-of-california-irvine-the-paul-merage-school-of-business',short='Merage',site='https://merage.uci.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.44),gmatOld=dict(r=[620,720]),work=dict(min=2),workNote='The class average is 5 years.',engNote='You need a TOEFL or IELTS. Ask us for the exact score.',note='A GMAT or GRE is optional. It helps if you have not studied much maths. The averages are for the Class of 2025.',src='merage.uci.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=dict(ielts=7,toefl=80,hard=1,note='Merage also needs at least 6.0 in each IELTS part.'),note='A GMAT or GRE is optional. With a 3-year degree you also need a 1-year diploma in the same field, or a master\'s degree.',src='merage.uci.edu, Dec 2026')),
  'Master in Management','Master of Professional Accountancy','Master of Innovation and Entrepreneurship','Flex MBA'],
 career=jobs(91,'of full-time MBA graduates had a job within 6 months',[],'merage.uci.edu, Dec 2026'),
 aid=dict(s='Automatic',t='Merage looks at every business analytics applicant for scholarships, and 9 in 10 new students get one. Applying early helps.'),
 dates=dict(intake='Summer 2027',url='https://merage.uci.edu/programs/masters/master-science-business-analytics/admissions.html',rounds=['2026-10-15','2026-12-01',('Round 3, advised for international','2027-02-01'),('Round 4, last for international','2027-04-01'),('Round 5, US only','2027-06-01')]))

HE=dict(eng=dict(ielts=6.5,hard=1,note='Henley also needs at least 5.5 in each IELTS part.'),note="You need a good second class degree. For India this means 50% to 85%, or 6.0 to 8.5 out of 10, depending on your university. A 3-year bachelor's degree is fine.",src='henley.ac.uk and reading.ac.uk, Dec 2026')
S('henley-business-school',short='Henley',site='https://www.henley.ac.uk/',route='uk-direct',main='finance',
 courses=[c('management','Management',1,'MSc Management',HE),c('finance','Finance',2,'MSc Finance',HE),
  'MSc Investment Management','MSc Finance, FinTech and Data Analytics','MSc International Accounting and Finance'],
 career=dict(s='88% placed',big='88%',t="of 2024 master's graduates who answered had a job or were studying further within 1 year",by=[],src='henley.ac.uk, Dec 2026'),
 aid=dict(s='For strong marks',t='Henley has Excellence Scholarships for its master\'s courses.'),
 dates=dict(intake='September 2027',url='https://www.henley.ac.uk/study/masters/msc-management',roll=('Advised by 1 July','Henley has no fixed closing date and stops when the course is full. It advises students from abroad to apply by 1 July.')))

RP=dict(eng=dict(ielts=6.5,toefl=88,toeflNew=4.5,hard=1,note=''),note='Lally asks for at least 3.0 out of 4, and prefers 3.3 or more. A GMAT or GRE is optional.',src='rpi.edu, Dec 2026')
S('rensselaer-polytechnic-lally',short='Lally',site='https://lally.rpi.edu/',route='us-direct',main='supply-chain',
 courses=[c('mba','MBA',0,'MBA',RP),c('finance','Finance',2,'MS in Quantitative Finance and Risk Analytics',RP),c('msba','Business Analytics',3,'MS in Business Analytics',RP),
  c('supply-chain','Supply Chain',5,'MS in Supply Chain Management',RP),'MS in Information Technology'],
 aid=dict(s='Automatic',t='Lally looks at every applicant for scholarships based on merit. There are few, and many compete for them.'),
 dates=dict(intake='Fall 2027',url='https://gradadmissions.rpi.edu/deadlines-and-requirements/lally-school-management-application-deadlines',rounds=['2026-11-01','2026-12-15','2027-02-01','2027-03-01','2027-04-15']))

AG={'4':2,'10':5,'100':50,'h10':': at least 5.0.','h100':': at least 50%.','src':"Aston's guide for a 2:2 from India"}
AS=dict(gpa=AG,eng=dict(ielts=6.5,toefl=93,toeflNew=4.5,hard=1,note='Aston also needs 6.0 in each IELTS part, with one part allowed at 5.5. High English marks in Standard XII can replace the test.'),note='Aston asks for a 2:2 honours degree.',src='aston.ac.uk, Dec 2026')
S('aston-business-school',short='Aston',site='https://www.aston.ac.uk/',route='uk-direct',main='supply-chain',
 courses=[c('mba','MBA',0),c('management','Management',1,'Business and Management MSc',AS),c('finance','Finance',2),c('msba','Business Analytics',3,'Business Analytics MSc'),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Supply Chain Management MSc',AS),'International Business MSc'],
 aid=dict(s='Several for India',t='Aston has scholarships for students from India. You cannot join two, so Aston gives you the biggest one you can get.'),
 dates=dict(intake='September 2027',url='https://www.aston.ac.uk/study/postgraduate/how-to-apply/application-deadlines',roll=('Ask us for the date','Aston has shown closing dates only for January 2027 so far, and not yet for April or September 2027.')))

BE=dict(ielts=7.5,toefl=100,note='These are advised scores, not a cut-off.')
S('babson-college-olin',short='Babson',site='https://www.babson.edu/graduate/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=BE,workNote='The class average is about 5 to 7 years.',note='You do not need a GMAT or GRE. You can finish in 2 years, or in 1 year from summer. The 1-year MBA closes earlier.',src='babson.edu, Dec 2026')),
  c('management','Management',1,'MS in Management in Entrepreneurial Leadership',dict(eng=BE,src='babson.edu, Dec 2026')),
  'MS in Finance','MS in Business Analytics'],
 career=jobs(80,'of MBA job seekers in the Class of 2025 took a job within 6 months. About 16% of the class started their own business.',[],'babson.edu, Dec 2026'),
 aid=dict(s='Automatic',t='Babson looks at every full-time applicant for merit awards.'),
 dates=dict(intake='Fall 2027',url='https://www.babson.edu/graduate/admissions/how-to-apply/deadlines/',rounds=['2026-11-01','2027-01-11',('Round 3, last advised for international','2027-03-29'),'2027-05-01','2027-06-10']))

RE=dict(ielts=6.5,toefl=88,toeflNew=4.5,hard=1,note='')
S('rit-saunders',short='RIT',site='https://www.rit.edu/business/',route='us-direct',main='supply-chain',
 courses=[c('mba','MBA',0,'MBA',dict(eng=RE,note='RIT advises 3.0 out of 4 or more. With a degree from outside the US you need a GMAT or GRE.',src='rit.edu, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3,'MS in Business Analytics'),
  c('supply-chain','Supply Chain',5,'MS in Global Supply Chain Management',dict(eng=RE,note='RIT advises 3.0 out of 4 or more. A GMAT or GRE is optional, but advised if your degree is from outside the US.',src='rit.edu, Dec 2026'))],
 career=dict(s='100% placed',big='100%',t='is the outcomes rate RIT shows for graduates of its supply chain course',by=[],src='rit.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://www.rit.edu/study/global-supply-chain-management-ms',rounds=[('Priority','2027-01-15'),('Standard','2027-03-01')]))

AE=dict(ielts=7,toefl=90,hard=1,note='This course does not take Duolingo or PTE.')
S('alabama-manderson',short='Manderson',site='https://manderson.culverhouse.ua.edu/',route='us-direct',main='supply-chain',
 courses=[c('mba','MBA',0,'Manderson MBA',dict(gpa=dict(avg4=3.73),gmat=dict(min=485),eng=dict(ielts=7,toefl=100,hard=1,note=''),workNote='No minimum is given.',note='You need at least 3.0 out of 4, and a GMAT or a GRE total of 300. The average grade is for 2024. The rounds close on 15 October, 15 January, 1 March and 15 May.',src='manderson.culverhouse.ua.edu, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MS in Supply Chain Analytics',dict(gmat=dict(min=545),gmatOld=dict(min=580),eng=AE,note='A GRE total of 307 also works. You need a B- or better in calculus. Until fall 2027 this course is called MS in Operations Management.',src='manderson.culverhouse.ua.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://manderson.culverhouse.ua.edu/programs/specialized-masters/operations-management/',roll=('Open all year','Alabama takes applications for this course all year and has no fixed closing date. You can start in fall, spring or summer.')))

S('texas-at-dallas-naveen-jindal',short='UT Dallas',site='https://jindal.utdallas.edu/',route='us-direct',main='marketing',
 courses=[c('marketing','Marketing',4,'MS in Marketing',dict(gpa=dict(avg4=3.3),eng=dict(ielts=6.5,toefl=80,hard=1,note='You do not need a test if your degree was taught in English.'),note='A GMAT or GRE is optional. UT Dallas takes 3-year degrees.',src='jindal.utdallas.edu, Dec 2026')),
  'MS in Finance','MS in Business Analytics and Artificial Intelligence','MS in Supply Chain Management','MS in Accounting and Analytics','MS in Energy Management','MS in Financial Technology and Analytics','MS in Healthcare Leadership and Management','MS in Information Technology and Management','MS in Innovation and Entrepreneurship','MS in International Management Studies','MS in Management Science','MS in Systems Engineering and Management','Full-Time MBA'],
 dates=dict(intake='Fall 2027',url='https://jindal.utdallas.edu/ms-marketing-faq/',rounds=[('Fall deadline','2027-05-01')]))
