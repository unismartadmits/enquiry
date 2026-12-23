# Batch 6: QS order 101-120. Facts read on the schools' own pages 23 and 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)
ET='America/New_York'
TEST=lambda s:f'{s} needs an English test such as IELTS or TOEFL if your degree was not taught in English. Ask us for the exact score.'

S('indiana-kelley',short='Kelley',site='https://kelley.iu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time +Flex MBA',dict(gpa=dict(avg4=3.38),gmat=dict(avg=618),greV=dict(avg=160),greQ=dict(avg=161),eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note=''),work=dict(avg=6),note='These are class averages, for the Class of 2028. Kelley normally wants a GMAT or GRE, and gives some waivers. The closing dates here are for the short first form. The full application is due about 2 weeks later.',src='kelley.iu.edu, Dec 2026')),
  'MS in Finance','MS in Information Systems','MS in Management','MS in Accounting with Data and Analytics','MS in the Business of Biotechnology and Life Sciences','MS in Business Analytics (online)','MS in Marketing (online)','Online MBA'],
 career=dict(s='92% got offers',big='91.6%',t='of the full-time MBA Class of 2025 had a job offer within 90 days',by=[['Consulting','22%'],['Finance','20%'],['Marketing and sales','20%']],src='kelley.iu.edu, Dec 2026'),
 aid=dict(s='In every round',t='Kelley keeps seats and financial aid open through all its rounds.'),
 dates=dict(intake='Fall 2027',url='https://kelley.iu.edu/programs/full-time-mba/admissions/process-timeline.html',rounds=['2026-10-01',('Round 2, advised for international','2026-12-15'),'2027-02-15','2027-04-01']))

KE=dict(ielts=6,toefl=80,note='KEDGE asks for more than these scores. You may not need a test if you studied in English.')
KM="You need a bachelor's degree of 3 or 4 years. KEDGE looks at your marks and interviews you, also to check your English. It lists no GMAT."
S('kedge-business-school',short='KEDGE',site='https://student.kedge.edu/',route='gen-pg',main='supply-chain',
 courses=[c('mim','Management',1,'Master in Management, Grande École',dict(eng=KE,note="You need a bachelor's degree from outside France, with at least 2 years of study outside France. A GMAT or GRE is advised, not a must.",src='student.kedge.edu, Dec 2026')),
  c('finance','Finance',2,'MSc Finance',dict(note=KM,src='student.kedge.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MSc Data Analytics for Business',dict(note=KM,src='student.kedge.edu, Dec 2026')),
  c('marketing','Marketing',4,'MSc Marketing'),
  c('supply-chain','Supply Chain',5,'MSc Global Supply Chain Management (ISLI)',dict(note=KM,src='student.kedge.edu, Dec 2026')),
  'MSc International Business','MSc Business Transformation for Sustainability','MSc Business Law','MSc Sales and Business Development','MSc International Sport and Event Management','MSc International Trade and Maritime Logistics','MSc International Purchasing and Innovation Management','MSc Arts and Creative Industries Management','MSc Creative Tourism Management','MSc Creativity and Design Management','MSc Wine and Spirits Management','MSc Wine and Hospitality Management','Full-time MBA'],
 career=dict(s='95% got jobs',big='95%',t='of students on the supply chain course are hired before they graduate',by=[],src='student.kedge.edu, Dec 2026'),
 aid=dict(s='Several kinds',t='KEDGE has scholarships for strong marks, for social need and for students from varied backgrounds.'),
 dates=dict(intake='September 2027',url='https://student.kedge.edu/how-to-apply',name='Session',rounds=['2026-11-08','2026-11-22','2026-12-06','2027-01-03','2027-01-17','2027-01-31','2027-02-14','2027-02-28','2027-03-14']))

BA=dict(ielts=6.5,hard=1,note='Bath also needs at least 6.0 in each IELTS part.')
BT=dict(s='First by 4 Feb',t='The School of Management has scholarships with two dates: 4 February and 8 April 2027. You need an offer from Bath first, so apply early.')
S('university-of-bath-school-of-management',short='Bath',site='https://www.bath.ac.uk/schools/school-of-management/',route='uk-direct',main='msba',
 courses=[c('msba','Business Analytics',3,'MSc Business Analytics',dict(eng=BA,note='Bath asks for a 2:2 to 2:1 degree or equal, depending on your university. It must include a lot of maths or numbers. Some computer programming helps.',src='bath.ac.uk, Dec 2026')),
  'MSc Management','MSc International Management','MSc Finance','MSc Marketing','Full-time MBA'],
 aid=BT,
 dates=dict(intake='September 2027',url='https://www.bath.ac.uk/guides/how-to-apply-for-a-school-of-management-msc/',rounds=[('If you apply from outside the UK','2027-06-30'),('If you live in the UK','2027-08-31')]))

C1={'10':6,'100':60,'low':{'10':6,'100':55,'t':'less for some colleges'},'h10':': at least 6.0. Amity University needs 6.5.','h100':': 55% to 60%, depending on your university.','src':"Cardiff's guide for a 2:1 from India"}
C2={'10':5.5,'100':55,'low':{'10':5.5,'100':50,'t':'less for some colleges'},'h10':': at least 5.5. Amity University needs 6.0.','h100':': 50% to 55%, depending on your university.','src':"Cardiff's guide for a 2:2 from India"}
CE=dict(ielts=6.5,hard=1,note='Cardiff also needs at least 5.5 in each IELTS part.')
CX=dict(gpa=C2,eng=CE,note='Cardiff asks for a 2:2 honours degree in any subject.',src='cardiff.ac.uk, Dec 2026')
S('cardiff-business-school-cardiff-university',short='Cardiff',site='https://www.cardiff.ac.uk/business-school',route='uk-rg',main='supply-chain',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gpa=C1,eng=CE,work=dict(min=3),note='Cardiff asks for a 2:1 honours degree and a letter from your employer.',src='cardiff.ac.uk, Dec 2026')),
  c('management','Management',1,'Business Management MSc',CX),c('finance','Finance',2),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Digital Operations and Logistics Management MSc',CX),
  'AI + Management MSc'],
 aid=dict(s='One for the MBA',t='Cardiff has a Public Value Scholarship for students with an MBA place. Its Master\'s Excellence Scholarships are for UK students.'),
 dates=dict(intake='September 2027',url='https://www.cardiff.ac.uk/study/postgraduate/taught/courses/course/digital-operations-and-logistics-management-msc',roll=('By end of August','Cardiff normally closes applications at the end of August, and sooner if the course is full. Places go to those who apply first. Classes start on 27 September 2027.')))

TB=dict(ielts=6.5,toefl=90,note='You do not need a test if your last course was fully in English.')
S('tbs-education',short='TBS',site='https://www.tbs-education.com/',route='gen-pg',main='supply-chain',
 courses=[c('mim','Management',1,'Master in Management',dict(eng=TB,note="You need a bachelor's degree in any subject, and an interview.",src='tbs-education.com, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MSc Purchasing and Supply Chain Management',dict(eng=TB,note="With a 3-year bachelor's degree you take the 2-year course. With a 4-year degree you can take the 1-year course.",src='tbs-education.com, Dec 2026')),
  'MSc International Business (Barcelona)','MSc Brand Management and Creativity (Barcelona)','MSc Fashion and Luxury Marketing (Barcelona)','MSc Sustainable Financial Management with Data Analytics (Barcelona)','MSc Strategic AI Management (Barcelona)','MSc AI-Driven Digital Marketing and Analytics (Barcelona)','MSc Cultural Management (Barcelona)'],
 career=jobs(87,'of all MSc students at TBS get a job within 4 months of graduating',[],'tbs-education.com, Dec 2026'),
 dates=dict(intake='September 2027',url='https://www.tbs-education.com/programs/master-of-science-programs/faq/',roll=('Ask us for the date','TBS does not show a closing date for its MSc courses. It answers within days of your video interview. Most courses start once a year, in September.')))

S('dartmouth-tuck',short='Tuck',site='https://tuck.dartmouth.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Tuck MBA',dict(gpa=dict(avg4=3.5),gmat=dict(r=[635,735]),greV=dict(r=[155,166]),greQ=dict(r=[156,167]),work=dict(r=[4,9]),workNote='The class average is 6 years.',engNote='Tuck takes IELTS, TOEFL, PTE and Duolingo, and gives no minimum score. You do not need a test if your university teaches only in English.',note='The ranges cover the middle 80% of the Class of 2028. The average GMAT was 682.',src='tuck.dartmouth.edu, Dec 2026'))],
 career=dict(s='90% got offers',big='90%',t='of the Class of 2026 who looked for a job had an offer within 3 months',by=[['Consulting','38%'],['Finance','26%'],['Technology','12%']],src='tuck.dartmouth.edu, Dec 2026'),
 aid=dict(s='No extra form',t='Tuck looks at every applicant for scholarships based on merit. You do not apply for them separately.'),
 dates=dict(intake='Fall 2027',url='https://tuck.dartmouth.edu/admissions/important-dates',tz=ET,rounds=['2026-09-24 17:00',('Round 2, last advised for international','2027-01-05 17:00'),'2027-03-24 17:00']))

S('emory-goizueta',short='Goizueta',site='https://goizueta.emory.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Two-Year MBA',dict(gpa=dict(avg4=3.43),eng=dict(ielts=7,toeflNew=5,note='These are advised scores, not a cut-off.'),work=dict(avg=6),workNote='You need at least 2 years.',note='You need a GMAT, GRE or Executive Assessment. You can ask for a waiver with 2 years of work and strong number skills.',src='goizueta.emory.edu, Dec 2026')),
  c('finance','Finance',2,'Master of Finance'),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.63),work=dict(avg=2.8),engNote='You need a TOEFL unless your degree was taught in English. Ask us for the exact score.',note='From abroad you need a GMAT or GRE. Goizueta considers a 3-year degree, and extra work or study makes you stronger. You must have studied calculus and statistics.',src='goizueta.emory.edu, Dec 2026')),
  'Master in Management','Master of Accounting','Master in Business for Veterans','One-Year MBA','Evening MBA','Executive MBA'],
 career=dict(s='92% took jobs',big='92%',t='of two-year MBA graduates accepted a job within 3 months, as a 10-year average. For the Class of 2025 the school shows 82%.',by=[['Consulting','53%'],['Finance','21%'],['Marketing and sales','12%']],src='goizueta.emory.edu, Dec 2026'),
 aid=dict(s='Apply by 6 Jan',t='Goizueta advises you to apply by round 2, 6 January 2027, to be fully considered for scholarships.'),
 dates=dict(intake='Fall 2027',url='https://goizueta.emory.edu/full-time-mba/two-year-mba/admissions',rounds=['2026-09-30','2027-01-06','2027-03-17']))

SG={'100':60,'low':{'100':55,'t':'less for some colleges'},'h100':': about 60%. Some universities, such as Mumbai, Delhi and Calcutta, and the IITs and IIMs, can have 55%.','src':"Strathclyde's guide for India"}
SX=dict(ielts=6.5,hard=1,note='Strathclyde also needs at least 5.5 in each IELTS part.')
S('strathclyde-business-school',short='Strathclyde',site='https://www.strath.ac.uk/business/',route='uk-direct',main='marketing',
 courses=[c('finance','Finance',2,'MSc Finance',dict(gpa=SG,eng=SX,note='Your degree must be in accounting, economics, business or a subject with a lot of numbers.',src='strath.ac.uk, Dec 2026')),
  c('msba','Business Analytics',3),
  c('marketing','Marketing',4,'MSc Marketing',dict(gpa=SG,eng=SX,note='This course is for graduates who have not studied marketing. A business degree is fine if it had little marketing in it.',src='strath.ac.uk, Dec 2026')),
  'MSc Business Analysis and Consulting','MSc Business and Management','MSc International Marketing','MSc Finance and Management','MSc Financial Technology','MSc Accounting, Finance and Data Analytics','MSc Investment and Finance','MSc Sustainable Finance','MSc Quantitative Finance','MSc Economics and Finance','MSc Applied Economics'],
 aid=dict(s='Automatic',t='Strathclyde looks at every master\'s student from abroad who has an offer. Awards start in November, so an early offer helps.'),
 dates=dict(intake='September 2027',url='https://www.strath.ac.uk/studywithus/postgraduatetaught/applicationdeadlines/',roll=('Ask us for the date','Strathclyde has shown closing dates only for January 2027 so far, and not yet for September 2027. Scholarships are decided until 31 July 2027, so apply early.')))

S('neoma-business-school',short='NEOMA',site='https://neoma-bs.com/',route='gen-pg',main='mim',
 courses=[c('mim','Management',1,'Master in Management',dict(engNote='You need a TOEIC, TOEFL, IELTS, Cambridge or Duolingo test. NEOMA does not show the exact score, so ask us.',note="You need a bachelor's degree of at least 3 years from outside France. A GMAT or GRE is advised, not a must.",src='neoma-bs.com, Dec 2026')),
  c('finance','Finance',2,'MSc International Finance',dict(engNote='You need a TOEIC, TOEFL, IELTS, Cambridge or Duolingo test. Passing CFA Level 1 can replace it.',note='For the 1-year course you need a 4-year degree, or a 3-year degree and 1 year of work. With only a 3-year degree you start with a pre-master year.',src='neoma-bs.com, Dec 2026')),
  'MSc International Financial Analysis','MSc Finance and Big Data','MSc Global Management'],
 career=dict(s='All had jobs',big='100%',t='of graduates had a job within 6 months, in the 2023 and 2024 surveys',by=[],src='neoma-bs.com, Dec 2026'),
 aid=dict(s='Some for abroad',t='NEOMA has a small number of scholarships kept for students from abroad. It looks at things such as strong marks.'),
 dates=dict(intake='September 2027',url='https://neoma-bs.com/programmes/master-management',rounds=[('Apply by the end of June','2027-06-30')]))

S('bath-school-of-management',short='Bath',site='https://www.bath.ac.uk/schools/school-of-management/',route='uk-direct',main='management',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(eng=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='Bath also needs at least 6.0 in each IELTS part.'),work=dict(min=3),note='Bath asks for a 2:1 degree or equal. You do not need a GMAT, but a score can help. From abroad, apply by 31 July 2027.',src='mba.bath.ac.uk, Dec 2026')),
  c('management','Management',1,'MSc Management',dict(eng=BA,note='Bath asks for a 2:2 to 2:1 degree or equal, depending on your university. This course is for graduates in subjects other than business.',src='bath.ac.uk, Dec 2026')),
  c('finance','Finance',2,'MSc Finance'),
  c('marketing','Marketing',4,'MSc Marketing',dict(eng=BA,workNote='You should have no more than 3 years.',note='Bath asks for a 2:2 to 2:1 degree or equal, depending on your university. It must include some business and marketing.',src='bath.ac.uk, Dec 2026')),
  'MSc Business Analytics','MSc International Management'],
 career=jobs(97,'of the 2024 MSc Management graduates had a job or an offer within 6 months',[],'bath.ac.uk, Dec 2026'),
 aid=BT,
 dates=dict(intake='September 2027',url='https://www.bath.ac.uk/guides/how-to-apply-for-a-school-of-management-msc/',rounds=[('If you apply from outside the UK','2027-06-30'),('If you live in the UK','2027-08-31')]))

NG={'10':7,'100':70,'low':{'10':6,'100':60,'t':'less for some colleges'},'h10':': 6.0 to 7.0, depending on your university.','h100':': 60% to 70%, depending on your university.','src':"Nottingham's guide for a 2:1 from India"}
NO=dict(ielts=6.5,hard=1,note='Nottingham also needs at least 6.0 in each IELTS part. Degrees from many Indian universities can replace the test.')
S('nottingham-university-business-school',short='Nottingham',site='https://www.nottingham.ac.uk/business/',route='uk-rg',main='supply-chain',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gpa=NG,eng=dict(ielts=7,hard=1,note='Nottingham also needs at least 6.0 in each IELTS part.'),work=dict(min=3),workNote='Nottingham asks for 3 to 5 years, with some management.',note='Nottingham asks for a 2:1 degree in any subject, and an interview.',src='nottingham.ac.uk, Dec 2026')),
  c('management','Management',1,'Management MSc',dict(gpa=NG,eng=NO,note='Nottingham asks for a 2:1 degree in a subject other than business or management.',src='nottingham.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3,'Business, Analytics and AI MSc'),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Supply Chain and Operations Management MSc',dict(gpa=NG,eng=NO,note='Nottingham asks for a 2:1 degree in business, engineering or a science subject.',src='nottingham.ac.uk, Dec 2026')),
  'Business and Management MSc','International Business MSc','Entrepreneurship, Innovation and Management MSc'],
 aid=dict(s='No extra form',t='Nottingham has scholarships for students starting in 2027. You do not have to apply for them separately.'),
 dates=dict(intake='September 2027',url='https://www.nottingham.ac.uk/pgstudy/course/taught/supply-chain-and-operations-management-msc',roll=('Until the course is full','Nottingham shows no closing date. It can stop taking applications when the course is full, so apply early. Classes start in September 2027.')))

S('trinity-college-dublin',short='Trinity',site='https://www.tcd.ie/business/',route='ie-pg',main='management',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gmat=dict(min=555),greV=dict(min=150),greQ=dict(min=150),eng=dict(ielts=7,toefl=100,hard=1,note='Trinity also needs at least 6.5 in each IELTS part.'),work=dict(min=3),note='You can apply without a GMAT or GRE, but Trinity may ask for one. These are the lowest scores it likes to see. There is no fixed closing date for the MBA.',src='tcd.ie, Dec 2026')),
  c('management','Management',1,'MSc in Management',dict(eng=dict(ielts=6.5,toefl=90,hard=1,note='Trinity also needs at least 6.0 in each IELTS part, or 21 in each TOEFL part.'),note='Trinity asks for a 2:1 honours degree or equal. It may ask for a GMAT in some cases.',src='tcd.ie, Dec 2026')),
  c('finance','Finance',2,'MSc in Finance',dict(eng=dict(ielts=6.5,toefl=90,hard=1,note='Trinity also needs at least 6.0 in each IELTS part, or 21 in each TOEFL part.'),note='Trinity asks for a 2:1 honours degree or equal. It may ask for a GMAT in some cases.',src='tcd.ie, Dec 2026')),
  'MSc in Accounting and Analytics','MSc in Business Analytics and AI for Management','MSc in Digital Marketing Strategy','MSc in Entrepreneurship and Innovation','MSc in Financial Risk Management','MSc in Human Resource Management','MSc in International Management','MSc in Law and Finance','MSc in Marketing','MSc in Operations and Supply Chain Management','MSc in Responsible Business and Sustainability'],
 career=dict(s='91% got jobs',big='91%',t='of MSc in Management graduates had a job after 9 months',by=[],src='tcd.ie, Dec 2026'),
 aid=dict(s='Several, for MBA',t='Trinity has MBA scholarships for merit, for women leaders, for founders and for social impact.'),
 dates=dict(intake='September 2027',url='https://www.tcd.ie/business/programmes/masters-programmes/faqs/',rounds=[('Closing date, sooner if full','2027-07-31')]))

CW=dict(engNote=TEST('Weatherhead'),note='A GMAT or GRE is optional, and there is no minimum score.',src='case.edu, Dec 2026')
S('case-western-weatherhead',short='Weatherhead',site='https://case.edu/weatherhead/',route='us-direct',main='supply-chain',
 courses=[c('finance','Finance',2,'Master of Finance',CW),c('msba','Business Analytics',3,'Master of Business Analytics and Intelligence',CW),
  c('supply-chain','Supply Chain',5,'Master of Supply Chain Management',CW),
  'Full-Time MBA','Part-Time MBA','Master of Accountancy','Online MBA in Product Management','Online MBA in Healthcare Management','Executive MBA'],
 aid=dict(s='Best by 31 Mar',t='Weatherhead gives priority for scholarships to students who apply by 31 March 2027.'),
 dates=dict(intake='August 2027',url='https://case.edu/weatherhead/academics/specialty-masters-programs/master-supply-chain-management/admission-information',rounds=[('Early action','2026-11-11'),('Early decision','2027-01-20'),('Scholarship priority','2027-03-31'),('Regular','2027-04-30'),('Final','2027-06-02'),('Extended, if seats are left','2027-07-30')]))

S1={'100':60,'h100':': at least 60%.','src':"Sheffield's guide for a 2:1 from India"}
S2={'100':55,'h100':': at least 55%.','src':"Sheffield's guide for a 2:2 from India"}
SH=dict(ielts=6.5,hard=1,note='Sheffield also needs at least 6.0 in each IELTS part.')
SM=dict(gpa=S1,eng=SH,note='Sheffield asks for a 2:1 honours degree in any subject.',src='sheffield.ac.uk, Dec 2026')
S('sheffield-university-management-school',short='Sheffield',site='https://sheffield.ac.uk/management',route='uk-rg',main='supply-chain',
 courses=[c('mba','MBA',0,'Sheffield MBA',dict(gpa=S2,eng=SH,work=dict(min=3),note='Sheffield asks for a 2:2 honours degree, and work after it that shows some management.',src='sheffield.ac.uk, Dec 2026')),
  c('management','Management',1,'Management MSc',SM),c('finance','Finance',2),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Logistics and Supply Chain Management MSc',SM),
  'Business Analytics MSc','International Management MSc','Management and International Business MSc','International Marketing and Management MSc','Strategic Marketing and Branding MSc'],
 aid=dict(s='Open to India',t='Sheffield has a master\'s scholarship that is open to students from India. Accept your offer before 4 pm UK time on 6 July 2027.'),
 dates=dict(intake='September 2027',url='https://sheffield.ac.uk/postgraduate/deadlines',rounds=[('If you need a visa','2027-08-26'),('If you do not need a visa','2027-09-03')]))

MI=dict(eng=dict(ielts=7,toefl=94,hard=1,note=''),note='A GMAT or GRE is not needed, but a score can help you get a bigger scholarship.',src='mbs.miami.edu, Dec 2026')
S('university-of-miami-business-school',short='Miami',site='https://www.mbs.miami.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',MI),c('finance','Finance',2,'MS in Finance',MI),c('msba','Business Analytics',3,'MS in Business Analytics',MI),
  'Master of International Business','MS in Management (hybrid)','Online MBA'],
 career=jobs(85,'of the MBA Class of 2025 who looked for a job took one within 3 months',[],'mbs.miami.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Miami gives scholarships based on merit, and most MBA students get one. Round 1 is the priority date.'),
 dates=dict(intake='Fall 2027',url='https://www.mbs.miami.edu/graduate/graduate-how-to-apply.html',rounds=['2026-10-01','2026-12-01','2027-02-01',('Round 4, last for international','2027-04-02'),('Final, US only','2027-06-01')]))

KN=dict(ielts=7,toefl=83,toeflNew=4.5,hard=1,note='')
S('knauss-school-of-business',short='Knauss',site='https://www.sandiego.edu/business/',route='us-direct',main='supply-chain',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.31),eng=KN,workNote='2 years is preferred, but not a must.',note='Knauss asks for at least 3.0 out of 4. A GMAT or GRE is not needed. You can do an online maths course instead.',src='sandiego.edu, Dec 2026')),
  c('finance','Finance',2,"Master's in Finance"),c('msba','Business Analytics',3,'MS in Business Analytics'),
  c('supply-chain','Supply Chain',5,'MS in Supply Chain Management',dict(gpa=dict(avg4=3.23),eng=KN,work=dict(min=2),workNote='Knauss can skip this if you studied supply chain or industrial engineering.',note='A GMAT or GRE is not needed. There is no minimum grade.',src='sandiego.edu, Dec 2026')),
  'MS in Accountancy','MS in Taxation','MS in Real Estate','Part-Time MBA','Flex MBA'],
 aid=dict(s='Apply early',t='Knauss gives scholarships to those who apply first, so an early round helps.'),
 dates=dict(intake='Fall 2027',url='https://www.sandiego.edu/business/admission-and-aid/graduate/msscm-how-to-apply.php',rounds=['2026-11-01','2027-01-15','2027-03-01','2027-04-01',('Round 5, last for international','2027-05-01'),('Extended, US only','2027-07-15')]))

S('luiss-business-school',short='Luiss',site='https://businessschool.luiss.it/en/',route='gen-pg',main='management',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gmat=dict(min=515),greV=dict(min=145),greQ=dict(min=145),eng=dict(ielts=7,toefl=100,note="With these scores you skip the school's own English test."),work=dict(min=3),note="You do not need a GMAT or GRE, because Luiss has its own test. If you send one, it very rarely takes a lower score than these.",src='businessschool.luiss.it, Dec 2026')),
  c('management','Management',1,"Strategic Management, master's degree",dict(gmat=dict(min=515),greV=dict(min=154),greQ=dict(min=154),note='From outside the EU you need a GMAT or a GRE from the last 3 years. You choose one course, and you cannot change it later.',src='luiss.it, Dec 2026')),
  c('finance','Finance',2,'Corporate Finance (Master in Financial Management)'),c('msba','Business Analytics',3),
  'Marketing','Data Science and Management','Global Management and Politics','Accounting, Financial Management and Control','Economics, Data and Policy Analysis','Agentic AI for Business','Agentic AI for Entrepreneurship'],
 aid=dict(s='Several, for MBA',t='Luiss has MBA scholarships for merit, for women leaders, for science and tech graduates and for students from abroad. Send a motivation letter with your application.'),
 dates=dict(intake='Autumn 2027',url='https://www.luiss.it/en/orientation-and-admissions/admission-procedures/masters-degree-admissions/admission-masters-degrees-20262027-extra-eu/certified-selection-students-outside-eu-and-schengen-area',rounds=[('If you are from outside the EU','2027-03-31')]))

PA=dict(eng=dict(ielts=6.5,toeflNew=4,hard=1,note=''),note='You do not need a GMAT or GRE if you have 3.0 out of 4 or more. Lubin takes a 3-year degree from India for every course except accounting.',src='pace.edu, Dec 2026')
S('lubin-school-of-business-pace-university',short='Lubin',site='https://www.pace.edu/lubin',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',PA),c('management','Management',1),c('finance','Finance',2,'MS in Financial Risk Management',PA),
  c('marketing','Marketing',4,'MS in Marketing, Social Media and Mobile Marketing',PA),
  'MS in Marketing Analytics','MS in Financial Operations and Technology','MS in Accounting Data Analytics and Technologies','MS in Public Accounting','MS in Human Resources Management (online)','Online MBA'],
 career=dict(s='96% placed',big='96%',t="of the Class of 2025 master's graduates were in a job, more study or service",by=[],src='pace.edu, Dec 2026'),
 aid=dict(s='Automatic',t='Pace looks at every applicant for scholarships based on merit.'),
 dates=dict(intake='Fall 2027',url='https://catalog.pace.edu/graduate/general-university/graduate-admissions/application-deadlines/',rounds=[('Last date for international','2027-06-01'),('US only','2027-08-01')]))

LU=dict(ielts=6.5,toefl=90,hard=1,note='Lund also needs at least 5.5 in each IELTS part, or 20 in TOEFL writing.')
S('lusem',short='Lund',site='https://www.lusem.lu.se/',route='gen-pg',main='finance',
 courses=[c('management','Management',1,"Management, one-year master's",dict(eng=LU,note="You need a bachelor's degree in a subject other than business or management. Lund looks at your marks and your statement of purpose.",src='lunduniversity.lu.se, Dec 2026')),
  c('finance','Finance',2,"Finance, one-year master's",dict(eng=LU,note="You need a bachelor's degree with at least 90 European credits (about 1.5 years) in business or economics. It must include microeconomics, finance and statistics. Lund picks students by their marks.",src='lunduniversity.lu.se, Dec 2026')),
  c('msba','Business Analytics',3,'Data Analytics and Business Economics'),c('marketing','Marketing',4,'International Marketing and Brand Management'),
  'Accounting and Finance','Economic Development and Growth','Economics','Entrepreneurship and Innovation','European and International Trade and Tax Law','Global Development, Population and Economic Change','Information Systems','International Strategic Management','Managing People, Organisations and Change'],
 aid=dict(s='Opens in February',t='The Lund University Global Scholarship is for students from outside the EU. It usually opens in early February and closes soon after.'),
 dates=dict(intake='August 2027',url='https://www.lunduniversity.lu.se/lubas/i-uoh-lu-EAGFN',rounds=[('Closing date','2027-01-15')]))

KO=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='')
S('american-kogod',short='Kogod',site='https://kogod.american.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.16),eng=KO,work=dict(avg=4.7),note='A GMAT or GRE is welcome, but not a must.',src='kogod.american.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance'),c('msba','Business Analytics',3,'MS in Business Analytics and AI'),c('marketing','Marketing',4,'MS in Marketing'),
  'MS in Accounting','MS in Sustainability Management','MS in International Relations and Business','Online MBA'],
 career=dict(s='94% placed',big='94%',t='of MBA graduates were in a job or graduate school within 6 months',by=[],src='kogod.american.edu, Dec 2026'),
 aid=dict(s='Apply by 15 Jan',t='Apply by 15 January 2027 to get priority for scholarships.'),
 dates=dict(intake='Fall 2027',url='https://kogod.american.edu/programs-admissions/mba/admissions/application-deadlines',rounds=[('Early','2026-10-15'),('Scholarship priority','2027-01-15'),('Final','2027-03-15')]))
