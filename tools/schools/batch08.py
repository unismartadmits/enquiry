# Batch 8: QS order 141-160. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)

S('rutgers-business-school-newark',short='Rutgers',site='https://www.business.rutgers.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=100,note='These are the average scores, not a cut-off.'),note='You need a GMAT, GRE or Executive Assessment. Some waivers are given.',src='business.rutgers.edu, Dec 2026')),
  c('msba','Business Analytics',3),
  c('supply-chain','Supply Chain',5,'MS in Supply Chain Management',dict(engNote='Rutgers needs an English test and does not show the IELTS score, so ask us.',note='Rutgers does not give student visas for this course, so it suits people who already live in the US. It likes 3.0 out of 4 or more, and some supply chain work.',src='business.rutgers.edu, Dec 2026')),
  'Master of Financial Analysis','MBA in Professional Accounting','MS in Business of Fashion','Part-Time MBA','Executive MBA'],
 career=jobs(91.4,'of full-time MBA graduates had a job within 3 months, as an average for 2020 to 2024',[],'business.rutgers.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://www.business.rutgers.edu/full-time-mba/application-deadlines',rounds=['2026-11-15','2027-01-15','2027-03-15','2027-05-15']))

SG={'100':60,'low':{'100':55,'t':'less for some colleges'},'h100':': about 60%. Some universities, such as Mumbai, Delhi and Calcutta, and the IITs and IIMs, can have 55%.','src':"Strathclyde's guide for India"}
SX=dict(ielts=6.5,hard=1,note='Strathclyde also needs at least 5.5 in each IELTS part.')
S('university-of-strathclyde-business-school',short='Strathclyde',site='https://www.strath.ac.uk/business/',route='uk-direct',main='management',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(eng=dict(ielts=6.5,hard=1,note=''),work=dict(min=3),workNote='It must be full-time work after your degree, where you managed people and resources.',note='Strathclyde asks for a university degree or an equal qualification.',src='strath.ac.uk, Dec 2026')),
  c('management','Management',1,'MSc Business and Management',dict(gpa=SG,eng=SX,note='Strathclyde asks for a second class honours degree in a subject other than business or management.',src='strath.ac.uk, Dec 2026')),
  'MSc Marketing','MSc Finance','MSc Business Analysis and Consulting','MSc International Marketing','MSc International Management','MSc Finance and Management','MSc Financial Technology','MSc Accounting, Finance and Data Analytics','MSc Investment and Finance','MSc Sustainable Finance','MSc Quantitative Finance','MSc Economics and Finance','MSc Applied Economics'],
 aid=dict(s='Automatic',t='Strathclyde looks at every master\'s student from abroad who has an offer. Awards start in November, so an early offer helps.'),
 dates=dict(intake='September 2027',url='https://www.strath.ac.uk/studywithus/postgraduatetaught/applicationdeadlines/',roll=('Ask us for the date','Strathclyde has shown closing dates only for January 2027 so far, and not yet for September 2027. Scholarships are decided until 31 July 2027, so apply early.')))

S('north-carolina-kenan-flagler',short='Kenan-Flagler',site='https://www.kenan-flagler.unc.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.4),gmat=dict(r=[605,715]),eng=dict(ielts=7,toeflNew=5,hard=1,note=''),work=dict(avg=5),note='The GMAT range covers the middle 80% of the Class of 2027, with an average of 652. The average GRE total was 319. Some GMAT and GRE waivers are given.',src='kenan-flagler.unc.edu, Dec 2026'))],
 career=jobs(88,'of the MBA Class of 2025 had a job or an offer within 3 months',[['Finance','40%'],['Consulting','17%'],['General management','15%']],'kenan-flagler.unc.edu, Dec 2026'),
 aid=dict(s='Automatic',t='Kenan-Flagler looks at every admitted student for merit fellowships. Its top fellowship needs three extra essays.'),
 dates=dict(intake='Fall 2027',url='https://www.kenan-flagler.unc.edu/programs/mba/full-time-mba/admissions/requirements-deadlines/',rounds=['2026-09-30','2027-01-06',('Round 3, last for international','2027-03-03'),('Round 4, US only','2027-04-21')]))

FI=dict(ielts=7,toefl=100,toeflNew=5,note='These are the lowest scores Fisher advises.')
S('ohio-state-fisher',short='Fisher',site='https://fisher.osu.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.55),gmat=dict(avg=650),gmatOld=dict(avg=700),eng=FI,work=dict(avg=5.4),workNote='Fisher likes at least 2 years.',note='Most people need a GMAT or GRE, and the average GRE total is 314. The MBA closes on 1 April 2027 for students from abroad.',src='fisher.osu.edu, Dec 2026')),
  c('finance','Finance',2,'Specialized Master in Finance',dict(eng=FI,note='A GMAT or GRE is optional. Fisher asks for a 4-year bachelor\'s degree and strong number skills.',src='fisher.osu.edu, Dec 2026'))],
 career=offers(2025,87,[],'fisher.osu.edu, finance course, Dec 2026','within 6 months'),
 aid=dict(s='Automatic',t='Fisher looks at every admitted student for scholarships while the money lasts. Apply by 11 December or 19 February to get priority.'),
 dates=dict(intake='Autumn 2027',url='https://fisher.osu.edu/graduate/smf/admissions/applying-fisher',rounds=[('Scholarship priority 1','2026-12-11'),('Scholarship priority 2','2027-02-19'),('Last date for international','2027-05-28'),('US only','2027-07-19')]))

S('arizona-eller',short='Eller',site='https://eller.arizona.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(engNote='You need a TOEFL or IELTS. Eller does not take Duolingo for the MBA.',work=dict(min=3),note='A GMAT is preferred, and some waivers are given. The MBA closes on 15 January for students from abroad.',src='eller.arizona.edu, Dec 2026')),
  c('finance','Finance',2),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=dict(ielts=7,toefl=85,toeflNew=4.5,hard=1,note='Eller also needs at least 6.0 in each IELTS part.'),note='Eller asks for at least 3.0 out of 4. A GMAT or GRE is not needed, but you may have a short online interview.',src='eller.arizona.edu, Dec 2026')),
  c('marketing','Marketing',4),'One Year MBA','Online MBA'],
 dates=dict(intake='Summer 2027',url='https://eller.arizona.edu/programs/masters/business-analytics/admissions',rounds=['2026-10-19','2026-12-14',('Round 3, last for international','2027-02-01'),('Round 4, US only','2027-03-31'),('Final, US only','2027-06-14')]))

EX=dict(engNote='You need an English test at B2 level, such as IELTS or TOEFL. Ask us for the exact score.',note='With a 3-year degree you start in year 1. With a 4-year degree you can start in year 2.',src='excelia-group.com, Dec 2026')
S('excelia-business-school',short='Excelia',site='https://www.excelia-group.com/',route='gen-pg',main='supply-chain',
 courses=[c('mim','Management',1,'Master in Management'),c('finance','Finance',2),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MSc in Sustainable Global Supply Chain Management',EX),
  'MSc in International Business Management','MSc in International Corporate Finance'],
 aid=dict(s='Eiffel',t='Excelia puts forward its strongest master\'s students from abroad for the French government\'s Eiffel scholarship.'),
 dates=dict(intake='September 2027',url='https://www.excelia-group.com/student-services/international-students/apply/applying-5-steps',roll=('Open all year','Excelia takes applications all year and 2027 is open. You hear back within 6 days of your interview. Courses start in January and September.')))

S('rennes-school-of-business',short='Rennes',site='https://www.rennes-sb.com/',route='gen-pg',main='supply-chain',
 courses=[c('mim','Management',1,'Master in Management'),c('finance','Finance',2,'MSc in International Finance'),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MSc in Logistics, Supply Chain and Purchasing',dict(eng=dict(ielts=5.5,toeflNew=4,hard=1,note='You do not need a test if you studied in English.'),note="You need a bachelor's degree of at least 3 years.",src='rennes-sb.com, Dec 2026')),
  'MSc in International Management','MSc in Cyber Security and Risk Management','MSc in International Negotiation and Business Development'],
 career=jobs(94,'of supply chain graduates had a job within 6 months',[],'rennes-sb.com, Dec 2026'),
 aid=dict(s='By 30 June',t='Rennes has an Excellence Scholarship for strong marks, open until 30 June. Students from India can also try for the Charpak scholarship from the French Embassy.'),
 dates=dict(intake='September 2027',url='https://www.rennes-sb.com/programmes/postgraduate/discover-masters/master-of-science-in-international-management/',roll=('Ask us for the date','Rennes has several start dates a year, and the closing dates change every year. It does not show them on its course pages.')))

XE=dict(engNote='You need an English test, or enough English marks in your past studies. Ask us for the exact score.',note='Exeter asks for a 2:2 honours degree in any subject.',src='exeter.ac.uk, Dec 2026')
S('university-of-exeter-business-school',short='Exeter',site='https://www.exeter.ac.uk/',route='uk-rg',main='marketing',
 courses=[c('mba','MBA',0,'The Exeter MBA'),c('management','Management',1,'MSc Management'),c('finance','Finance',2),c('msba','Business Analytics',3),
  c('marketing','Marketing',4,'MSc Marketing',XE),
  'MSc Marketing Management','MSc Marketing and Business Analytics','MSc Business and Management','MSc International Business'],
 aid=dict(s='By 28 January',t='Exeter Excellence Scholarships for September 2027 close on 28 January 2027. You need an offer first, and then you write two short answers.'),
 dates=dict(intake='September 2027',url='https://www.exeter.ac.uk/study/postgraduate/applying/applicationdeadlines/',roll=('Advised by mid-July','Exeter has not shown its closing dates for September 2027 yet. It advises students from abroad to send a full application by mid-July.')))

S('ebs-university-for-business-and-law',short='EBS',site='https://www.ebs.edu/en',route='de-daad',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(eng=dict(ielts=7,toefl=95,toeflNew=5,hard=1,note='You do not need a test if your degree was taught in English.'),note="You need a bachelor's degree in any subject, an interview and one admission test. EBS takes the GMAT, GRE, CAT or its own test.",src='ebs.edu, Dec 2026')),
  c('finance','Finance',2),'Master in Marketing','Master in Real Estate','Full-time MBA','Executive MBA'],
 dates=dict(intake='August 2027',url='https://www.ebs.edu/en/ebs-business-school/study-programmes/master-in-management',roll=('Advised by 30 May','EBS has no closing date. If you need a visa, it advises you to apply by 30 May for August, or by 15 October for January.')))

S('penn-state-smeal-college-of-business',short='Smeal',site='https://www.smeal.psu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'One-Year MBA',dict(gpa=dict(avg4=3.47),work=dict(avg=1.1),engNote='You need an English test. Ask us for the exact score.',note='A GMAT is not needed. A 3-year Indian degree counts with a master\'s degree, a 1-year diploma or a CA. The averages are for the Class of 2026.',src='smeal.psu.edu, Dec 2026')),
  'Master of Business Analytics','Master of Accounting','Hybrid MBA'],
 dates=dict(intake='Fall 2027',url='https://oneyearmba.smeal.psu.edu/apply',roll=('Ask us for the date','The first round for fall 2027 closed on 1 October 2026. Smeal does not show the later dates on its apply page.')))

LG={'100':57,'low':{'100':50,'t':'less for listed colleges'},'h100':': 57%, or 50% if your university is on the NIRF ranking list.','src':"Loughborough's guide for a 2:2 from India"}
LE=dict(ielts=6.5,hard=1,note='Loughborough also needs at least 6.0 in each IELTS part.')
S('loughborough-school-of-business-and-economics',short='Loughborough',site='https://www.lboro.ac.uk/schools/business-school/',route='uk-direct',main='marketing',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=LG,eng=LE,work=dict(min=3),workNote='It should be management or professional work.',note='Loughborough asks for a 2:2 honours degree.',src='lboro.ac.uk, Dec 2026')),
  c('management','Management',1,'Management MSc'),c('finance','Finance',2),c('msba','Business Analytics',3),
  c('marketing','Marketing',4,'Marketing MSc',dict(gpa=LG,eng=LE,note='Loughborough asks for a 2:2 honours degree. This course is mostly for people who did not study business, but others can apply.',src='lboro.ac.uk, Dec 2026')),
  'International Business MSc','International Business Management MSc'],
 aid=dict(s='Yes, for this',t='Loughborough lists scholarships for its Marketing MSc. They depend on the year you start, so ask us what is open.'),
 dates=dict(intake='September 2027',url='https://www.lboro.ac.uk/study/postgraduate/apply/taught-applications/deadlines/',rounds=[('If you apply from outside the UK','2027-08-23')]))

S('fordham-university',short='Fordham',site='https://www.fordham.edu/',route='us-direct',main='marketing',
 courses=[c('marketing','Marketing',4,'MS in Marketing Intelligence',dict(engNote='You need an IELTS, TOEFL, PTE or Duolingo test. Ask us for the exact score.',note='A GMAT or GRE is optional. The course takes 3 terms.',src='gabelli.fordham.edu, Dec 2026')),
  'MS in Accounting','MS in Applied Statistics and Decision-Making','MS in Business Analytics','MS in Finance','MS in Information Technology','MS in Management','MS in Media Management','MS in Quantitative Finance','MS in Taxation'],
 career=dict(s='Nearly 90%',big='90%',t='or close to it, of job seekers from the marketing course had a full-time job within 90 days',by=[],src='gabelli.fordham.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Fordham gives scholarships based on merit. Applying in an early round helps.'),
 dates=dict(intake='Fall 2027',url='https://digital.gabelli.fordham.edu/viewbooks/ms-program/ms-in-marketing-intelligence/',roll=('Ask us for the date','We could not open Fordham\'s own page with the 2027 closing dates. Please ask us before you plan.')))

UF=dict(ielts=6.5,toefl=79,toeflNew=4.5,hard=1,note='')
S('university-of-south-florida-muma',short='Muma',site='https://www.usf.edu/business/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0),c('management','Management',1,'MS in Management'),c('finance','Finance',2),
  c('msba','Business Analytics',3,fit=dict(eng=UF,note='USF asks for at least 3.0 out of 4, for all its master\'s courses. A 3-year degree needs a check by an approved agency.',src='usf.edu, Dec 2026')),
  c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MS in Supply Chain Management',dict(gmatOld=dict(min=550),eng=UF,work=dict(min=3),note='USF does not give student visas for this course, because most of it is online. It is for people who already work in the US. The GMAT is only for those with less work experience.',src='usf.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.usf.edu/business/graduate/ms-supply-chain-management/application-process.aspx',roll=('Ask us for the date','USF does not show a closing date on its business course pages. Places are limited, so apply early.')))

ED=dict(ielts=7,toeflNew=5,hard=1,note='You do not need a test if your degree was fully in English.')
S('esmt-berlin',short='ESMT',site='https://esmt.berlin/',route='de-daad',main='mba',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(eng=ED,work=dict(min=3),workNote='The class average is 7 years.',note="You need a bachelor's degree of at least 3 years. Send a GMAT, GRE, Executive Assessment or ESMT's own online test.",src='esmt.berlin, Dec 2026')),
  c('management','Management',1,'Master in Global Management',dict(gmatOld=dict(min=600),eng=ED,workNote='You can have up to 24 months of work, not more.',note='A GMAT or GRE is not a must if you can show strong number skills. A GRE total under 304 is not strong enough. This course closes on 31 July 2027.',src='esmt.berlin, Dec 2026')),
  'Master in Innovation and Entrepreneurship','Master in Analytics and Artificial Intelligence','Global Online MBA','Executive MBA'],
 career=dict(s='95% got offers',big='95%',t='of Master in Global Management graduates had a job offer within 3 months',by=[],src='esmt.berlin, Dec 2026'),
 aid=dict(s='Apply early',t='ESMT gives scholarships as applications come in, so an early round helps. You can ask for one together with your application.'),
 dates=dict(intake='January 2028',url='https://esmt.berlin/mba-programs/full-time-mba/admissions',rounds=['2026-10-31','2026-12-15','2027-01-31','2027-03-31','2027-05-15','2027-06-30','2027-07-31','2027-08-31','2027-10-31','2027-12-15']))

IC=dict(engNote='You need an official English test at B2 level. Ask us for the exact score.',note='ICN asks for at least 60% overall, and 70% in English, maths and business subjects. The highest age is 35.',src='icn-artem.com, Dec 2026')
S('icn-business-school',short='ICN',site='https://www.icn-artem.com/en/',route='gen-pg',main='supply-chain',
 courses=[c('mim','Management',1,'Master in Management',{**IC,'note':'ICN asks for at least 60% overall, and 70% in English, maths and business subjects. The highest age is 28.'}),
  c('finance','Finance',2,'MSc Corporate Finance and Tech',IC),c('marketing','Marketing',4,'MSc Brand and Marketing Management',IC),
  c('supply-chain','Supply Chain',5,'MSc Smart and Sustainable Supply Chain Management',IC),'MSc Finance in M&A and Private Equity'],
 career=jobs(93.3,'of supply chain graduates have a job within 2 months',[],'icn-artem.com, Dec 2026'),
 aid=dict(s='Early bird too',t='ICN has merit scholarships for students from abroad. An early bird reduction is automatic if your file is complete by 30 April 2027.'),
 dates=dict(intake='September 2027',url='https://www.icn-artem.com/en/international/',roll=('June 2027','ICN closes in June 2027 for students from outside Europe, and gives no exact day. The early bird date is 30 April 2027.')))

S('loyola-university-of-chicago-quinlan',short='Quinlan',site='https://www.luc.edu/quinlan/',route='us-direct',main='marketing',
 courses=[c('finance','Finance',2),
  c('marketing','Marketing',4,'MS in Marketing',dict(engNote='You need an official English test if English is not your first language. Ask us for the exact score.',note='Quinlan asks for a personal statement if you have less than 3.0 out of 4. It lists no GMAT or GRE for this course.',src='luc.edu, Dec 2026'))],
 aid=dict(s='Automatic',t="Quinlan looks at every admitted student for its Dean's Merit Scholarship."),
 dates=dict(intake='Fall 2027',url='https://gpem.luc.edu/portal/program?name=marketingms',roll=('Open all year','Quinlan takes applications for this course all year, for fall and spring. Apply early so that you have time for your visa.')))

MO=dict(eng=dict(ielts=6,toefl=88,hard=1,note='You may not need a test if you studied in English for at least 1 year.'),note='For the 1-year course you need a 4-year degree, or a 3-year degree and 3 years of work in the field.',src='mbs-education.com, Dec 2026')
S('montpellier-mbs',short='Montpellier',site='https://www.mbs-education.com/international/',route='gen-pg',main='supply-chain',
 courses=[c('finance','Finance',2,'MSc Global Finance',MO),c('msba','Business Analytics',3,'MSc Big Data and Artificial Intelligence for Business',MO),
  c('marketing','Marketing',4,'MSc Strategic Marketing and Customer Intelligence',MO),c('supply-chain','Supply Chain',5,'MSc Supply Chain Management',MO),
  'MSc International Business','MSc Project Management','MSc Producer and Entertainment Manager'],
 aid=dict(s='A limited number',t='Montpellier gives a small number of scholarships to students from abroad, based on their admission results.'),
 dates=dict(intake='September 2027',url='https://www.mbs-education.com/international/our-programmes/programmes-master-of-science/msc-admission-process/admission-1-year-msc/',roll=('Around mid-May','Montpellier has not shown its 2027 dates yet. For 2026 it closed on 19 May for students living in India, a month before others.')))

NO='You need an IELTS, TOEFL, PTE or Duolingo test if your degree was not in English. Ask us for the exact score.'
S('northeastern-d-amoremckim',short="D'Amore-McKim",site='https://damore-mckim.northeastern.edu/',route='us-direct',main='management',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(engNote=NO,note='A GMAT or GRE is optional.',src='damore-mckim.northeastern.edu, Dec 2026')),
  c('management','Management',1,'MS in Management',dict(engNote=NO,note='A GMAT or GRE is optional. You need two letters of recommendation and a short statement.',src='damore-mckim.northeastern.edu, Dec 2026')),
  'MS in International Management','STEM MBA','AI MBA','MS in Finance and MBA','MS in Quantitative Finance and MBA','Online MBA'],
 career=jobs(90,'of 2024 full-time MBA graduates took a job within 1 year',[],'damore-mckim.northeastern.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://damore-mckim.northeastern.edu/admissions/deadlines/',rounds=['2026-11-01','2027-02-01',('Last date for international','2027-05-01')]))

S('manchester-metropolitan-university-business-school',short='Manchester Met',site='https://www.mmu.ac.uk/',route='uk-direct',main='management',
 courses=[c('management','Management',1,'MSc Management',dict(gpa={'4':3,'10':6,'100':55,'h10':': at least 6.0.','h100':': at least 55%.','src':"Manchester Met's guide for India"},eng=dict(ielts=6.5,hard=1,note=''),note='Manchester Met asks for a 2:2 honours degree. Some courses ask for more.',src='mmu.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),c('supply-chain','Supply Chain',5)],
 aid=dict(s='For abroad',t='Manchester Met has postgraduate scholarships for students from abroad. The list changes every year, so ask us what is open.'),
 dates=dict(intake='September 2027',url='https://www.mmu.ac.uk/study/postgraduate/course/msc-management',roll=('Ask us for the date','Manchester Met shows no closing date for this course. It starts in January and September.')))

S('the-university-of-sussex-business-school',short='Sussex',site='https://www.sussex.ac.uk/business-school/',route='uk-direct',main='supply-chain',
 courses=[c('mba','MBA',0),c('management','Management',1),c('finance','Finance',2),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Global Supply Chain and Logistics Management MSc',dict(gpa={'100':65,'low':{'100':50,'t':'less for some colleges'},'h100':': 50% to 65%, depending on your university.','src':"Sussex's guide for India"},eng=dict(ielts=6,hard=1,note='Sussex also needs at least 5.5 in each IELTS part.'),note='Sussex asks for a 2:2 honours degree in any subject.',src='sussex.ac.uk, Dec 2026'))],
 aid=dict(s='One for India',t='Sussex has an India Scholarship that you get without a form. Its page still shows 2026, so ask us about September 2027.'),
 dates=dict(intake='September 2027',url='https://www.sussex.ac.uk/study/masters/courses/global-supply-chain-and-logistics-management-msc',rounds=[('If you apply from outside the UK','2027-08-01'),('If you live in the UK','2027-09-01')]))
