# Batch 1: QS order 0-20. Facts read on the schools' own pages 22 Dec 2026; "Clear Admit" where that report was used.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
ET,PT,UK,PA='America/New_York','America/Los_Angeles','Europe/London','Europe/Paris'
CA='Clear Admit, Dec 2026'
NOTEST='An IELTS or TOEFL score is not needed.'

S('mit-sloan',short='MIT Sloan',site='https://mitsloan.mit.edu/',route='us-direct',
 courses=[c('mba','MBA',0,fit=dict(gpa=dict(avg4=3.74,m='median'),gmat=dict(r=[645,715]),greQ=dict(r=[160,170]),work=dict(avg=5),engNote='MIT Sloan does not take IELTS or TOEFL scores. It checks your English in the interview.',note='MIT Sloan asks for a GMAT or GRE but sets no minimum score or CGPA.',src='mitsloan.mit.edu and Clear Admit, Dec 2026')),
  c('mban','Business Analytics',3,'Master of Business Analytics'),c('mfin','Finance',2,'Master of Finance'),
  'Leaders for Global Operations (MBA and SM)','Master of Science in Management Studies','MIT Evening MBA','Sloan Fellows MBA','Executive MBA','System Design and Management','PhD','Undergraduate: Management, Analytics, Finance'],
 career=offers(2026,'90.4',[['Finance','27.3%'],['Technology','26.9%'],['Consulting','25.3%']],'mitsloan.mit.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='MIT Sloan gives merit fellowships. Every admitted student is considered, with no separate form, and international students can get them.'),
 dates=dict(intake='Fall 2027',url='https://mitsloan.mit.edu/mba/admissions/how-to-apply',tz=ET,rounds=['2026-09-29 15:00','2027-01-12 15:00']))

S('hec-paris',short='HEC Paris',site='https://www.hec.edu/',route='gen-pg',main='mba',
 courses=[c('mim','Management',1,'Master in Management'),c('mif','Finance',2,'Master in International Finance'),c('marketing','Marketing',4,'Master in Marketing'),
  c('mba','MBA',0,fit=dict(gmat=dict(avg=635),gmatOld=dict(avg=690),eng=dict(ielts=7,toeflNew=5,hard=1,note='HEC also needs at least 6.5 in each IELTS part.'),workNote='2 or more years is encouraged, and 2 to 10 years is ideal.',note='HEC asks for a GMAT or GRE but sets no minimum score.',src='hec.edu, Dec 2026')),
  'Data Science and AI for Business (with École Polytechnique)','Master in Economics and Finance','Master in Strategic Management','Master in Sustainability and Social Innovation','Master in Accounting, Finance and Management','X-HEC Entrepreneurs','Data and Finance (with École Polytechnique)','HEC and Yale double degree','Management and Business Law','Management and Public Affairs','Executive MBA','Bachelor programmes','PhD'],
 career=dict(s='82% placed',big='82%',t='of the MBA Class of 2026 had a job or an offer within 3 months',by=[],src='hec.edu, Dec 2026'),
 aid=dict(s='Merit and need',t='HEC gives MBA scholarships for merit and for financial need. Most admitted students are considered automatically. A few need an essay.'),
 dates=dict(intake='September 2027',url='https://www.hec.edu/en/mba-executive-mba/mba/admissions/application-deadlines',rounds=['2026-10-18','2026-11-15','2027-01-11','2027-02-15','2027-03-15','2027-04-12','2027-05-17','2027-06-14']))

S('harvard-business-school',short='Harvard',site='https://www.hbs.edu/',route='us-direct',
 courses=[c('mba','MBA',0,fit=dict(gpa=dict(avg4=3.77),gmat=dict(r=[645,735]),gmatOld=dict(r=[690,770]),greV=dict(r=[157,168]),greQ=dict(r=[159,170]),eng=dict(ielts=7.5,toefl=109,toeflNew=5,note='IELTS or TOEFL is not needed if your degree was taught only in English.'),work=dict(r=[3,7]),note='Harvard has no minimum CGPA, GMAT or GRE and looks at your whole application.',src='hbs.edu, Dec 2026')),
  c('ms-mba-engineering','MS/MBA: Engineering Sciences'),c('ms-mba-biotech','MS/MBA Biotechnology: Life Sciences'),'JD/MBA','MD/MBA','MBA/MPP',c('mba-mpa-id','MBA/MPA-ID'),c('phd','PhD programmes')],
 career=offers(2026,94,[['Finance','27%'],['Technology','25%'],['Consulting','20%']],'HBS report via Clear Admit, Dec 2026'),
 aid=dict(s='Based on need',t='About half of MBA students get a scholarship from the school. It is based on financial need.'),
 dates=dict(intake='Fall 2027',url='https://www.hbs.edu/mba/admissions/application-dates',tz=ET,rounds=['2026-09-09 12:00','2027-01-05 12:00']))

OXE=dict(ielts=7.5,toefl=110,hard=1,note='Oxford also needs at least 7.0 in each IELTS part. It does not accept TOEFL tests taken from 21 January 2026.')
OXI={'10':8,'100':70,'low':{'100':60},'h10':', for 4-year degrees such as BTech.','h100':': 70% from most colleges, or 60 to 65% from Institutions of National Importance such as IITs.'}
S('oxford-said',short='Oxford',site='https://www.sbs.ox.ac.uk/',route='uk-rg',main='mba',
 courses=[c('finance','Finance',2,'MSc Financial Economics',dict(gpa={**OXI,'4':3.3,'src':"Oxford's guide for a strong 2:1 from India"},gmat=dict(avg=698),gmatOld=dict(avg=750),greQ=dict(avg=170),eng=OXE,note='There is no minimum GMAT or GRE, but one of them is a must. Test averages are from the 2024 class. Work experience is not required.',src='sbs.ox.ac.uk and ox.ac.uk, Dec 2026')),
  c('mba','MBA',0,fit=dict(gpa={**OXI,'4':3.5,'src':"Oxford's guide for a 2:1 from India"},gmat=dict(min=595),gmatOld=dict(min=650),greV=dict(min=160),greQ=dict(min=160),eng=OXE,work=dict(min=2),note='There is no minimum GMAT or GRE. The numbers shown are what Oxford calls competitive. Lower marks can still be considered with strong career growth.',src='sbs.ox.ac.uk and ox.ac.uk, Dec 2026')),
  'MSc Applied Financial Economics','MSc Law and Finance',c('msc-ai-business','MSc AI for Business'),c('msc-mpm','MSc Major Programme Management'),c('msc-healthcare','MSc Global Healthcare Leadership'),c('ba-em','BA Economics and Management'),'DPhil Finance','DPhil Management'],
 career=offers('2024-25',75,[['Finance','38.6%'],['Consulting','22.2%'],['Industry','21.5%']],'sbs.ox.ac.uk, Jun 2026','within 90 days'),
 aid=dict(s='Mostly automatic',t='Most Oxford and Saïd scholarships need no extra form: if you meet the criteria, you are considered. Apply by the January deadline to be considered for University of Oxford scholarships.'),
 dates=dict(intake='September 2027',name='Stage',url='https://www.sbs.ox.ac.uk/programmes/mbas/oxford-mba',rounds=['2026-09-02','2026-10-05','2026-11-04','2027-01-06','2027-03-15','2027-04-30']))

LM=dict(gpa={'4':3.3,'src':'LBS asks for a UK 2:1 or a GPA of 3.3 and above.'},gmat=dict(min=555),engNote='LBS needs an English test such as IELTS or TOEFL if English is not your first language. A counsellor checks the score for you.',src='london.edu, Dec 2026')
S('london-business-school',short='LBS',site='https://www.london.edu/',route='uk-direct',main='mba',
 courses=[c('mim','Management',1,'Masters in Management',{**LM,'note':'LBS sets no minimum GMAT but recommends 555 or above.'}),
  c('mfa','Finance',2,'Masters in Financial Analysis',{**LM,'note':'LBS sets no minimum GMAT but recommends 555 or above. CFA Level 1 is accepted in place of a GMAT or GRE.'}),
  c('mam','Business Analytics',3,'Masters in Analytics and Management'),
  c('mba','MBA',0,fit=dict(gmat=dict(avg=645),greV=dict(min=160),greQ=dict(min=160),work=dict(avg=5.5),engNote=LM['engNote'],note='Most LBS students scored between 555 and 805 on the GMAT, and about 555 is usually the lowest it accepts.',src='london.edu, Dec 2026')),
  'Global Masters in Management','One-Year MBA','Masters in Finance (full-time)','Masters in Finance (part-time)','Executive MBA','EMBA-Global','Sloan Masters in Leadership and Strategy','PhD'],
 career=offers(2025,88,[],'london.edu, Dec 2026'),
 aid=dict(s='Available',t='LBS has scholarships and loans for MBA students. The current list is on its website.'),
 dates=dict(intake='August 2027',url='https://www.london.edu/masters-degrees/mba/apply',tz=UK,rounds=['2026-09-03 17:00','2027-01-08 17:00','2027-03-22 17:00']))

S('essec-business-school',short='ESSEC',site='https://www.essec.edu/en/',route='gen-pg',main='mba',
 courses=[c('marketing','Marketing',4,'Marketing Management and Digital'),c('supply-chain','Supply Chain',5,'International Business and Supply Chain Management'),
  c('mim','Management',1,'Master in Management',dict(eng=dict(ielts=6.5,toefl=95,toeflNew=5,hard=1,note=''),note='A GMAT, GRE or similar test is a must, but ESSEC publishes no minimum score.',src='essec.edu, Dec 2026')),
  c('mif','Finance',2,'Master in Finance'),
  c('mba','MBA',0,'Global MBA',dict(gmat=dict(avg=615),eng=dict(ielts=7,toefl=100,hard=1,note=''),work=dict(min=3),note='ESSEC prefers a GMAT of 585 or above.',src='essec.edu, Dec 2026')),
  'Data Sciences and Business AI (with CentraleSupélec)','MSc in Hospitality Management','Strategy and Management of International Business','Master in Luxury Management','Global BBA','BSc in AI, Data and Management Sciences','PhD'],
 career=dict(s='98% got jobs',big='98%',t='of Master in Management graduates who went to work had a job within 6 months',by=[],src='essec.edu, Dec 2026'),
 aid=dict(s='Available',t='ESSEC has several scholarships for MBA students. Applying in an early round gives you a better chance.'),
 dates=dict(intake='September 2027',url='https://www.essec.edu/en/program/global-mba/',rounds=[('Early round','2027-01-04'),('Next round','2027-02-01')]))

S('ecole-polytechnique-hec-paris',short='École Polytechnique / HEC',site='https://programmes.polytechnique.edu/en',route='gen-pg',
 courses=[c('dsaib','Business Analytics',3,'Data Science and AI for Business'),'Data and Finance (with HEC)','Economics, Data Analytics and Corporate Finance','AI for Markets and Quantitative Investment','Data and Economics for Public Policy','Trustworthy and Responsible AI','Large Language Models, Graphs and Applications','Visual and Creative AI','Internet of Things: Innovation and Management','Environmental Engineering and Sustainability Management','Energy Environment: Science, Technology and Management','Bachelor of Science','PhD'],
 facts='The two schools teach this course together. They accept the GMAT, GRE or TAGE MAGE and an English test, and publish no minimum scores.',src='hec.edu, Dec 2026',mainName='Data Science and AI for Business',
 dates=dict(intake='Fall 2027',url='https://www.hec.edu/en/master-s-programs/master-science-data-science-ai-business-x-hec/admissions',tz=PA,rounds=['2026-10-07 12:00','2026-11-26 12:00','2027-02-17 12:00','2027-04-28 12:00']))

S('stanford-graduate-school-of-business',short='Stanford',site='https://www.gsb.stanford.edu/',route='us-direct',
 courses=[c('mba','MBA',0,fit=dict(gpa=dict(avg4=3.8),gmat=dict(avg=695),gmatOld=dict(avg=743),greV=dict(avg=163),greQ=dict(avg=165),work=dict(avg=5.2),engNote='Students who took the TOEFL scored 113 on average.',note='Students in the newest class scored from 535 to 805 on the GMAT, and from 150 to 170 on GRE Quant.',src='gsb.stanford.edu, Dec 2026')),
  'MSx (one-year, experienced leaders)','JD/MBA','MD/MBA','MPP/MBA','MA Education/MBA','MS Computer Science/MBA','MS Electrical Engineering/MBA','MS Environment and Resources/MBA','PhD'],
 career=offers(2026,91,[['Technology','33%'],['Finance','32%'],['Consulting','12%']],'Stanford report via Clear Admit, Dec 2026'),
 aid=dict(s='Based on need',t='About half of MBA students get a fellowship. It is based only on financial need, and students of every nationality can get it.'),
 dates=dict(intake='Fall 2027',url='https://www.gsb.stanford.edu/programs/mba/admission/deadlines',tz=PT,rounds=['2026-09-09 16:00','2027-01-06 16:00','2027-04-07 16:00']))

S('ucla-anderson',short='UCLA Anderson',site='https://www.anderson.ucla.edu/',route='us-direct',main='mba',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.7),gmat=dict(avg=668),greQ=dict(avg=169),eng=dict(ielts=7.5,toeflNew=5,hard=1,note=''),work=dict(avg=1.5),note='UCLA asks for a GPA of at least 3.0 out of 4, or a B average at your college.',src='anderson.ucla.edu, Dec 2026')),
  c('mfe','Finance',2,'Master of Financial Engineering',dict(gpa=dict(avg4=3.47),gmat=dict(avg=675,m='median'),greV=dict(avg=159,m='median'),greQ=dict(avg=169,m='median'),workNote='Most students had 1 to 2 years.',note='These are class numbers, not minimums.',src='anderson.ucla.edu, Dec 2026')),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.5),gmat=dict(r=[635,695]),gmatOld=dict(r=[650,750]),greV=dict(avg=162),greQ=dict(avg=164),eng=dict(ielts=7,toefl=100,usual=1,note='Almost all students UCLA admits score at least this much.'),work=dict(avg=5.4),note='These are class numbers, not minimums.',src='anderson.ucla.edu, Dec 2026')),
  'Fully Employed MBA','Executive MBA','UCLA-NUS Executive MBA','PhD'],
 career=offers(2025,'76.3',[['Technology','28.3%'],['Consulting','25.6%'],['Finance','19.4%']],'anderson.ucla.edu, Mar 2026'),
 aid=dict(s='About 40% get one',t='About 40% of last year\'s incoming MBA class got a fellowship. Every admitted student is considered, with no separate form.'),
 dates=dict(intake='Fall 2027',url='https://www.anderson.ucla.edu/degrees/full-time-mba/admissions',tz=PT,rounds=['2026-10-01 23:59','2027-01-06 23:59','2027-04-07 23:59']))

S('michigan-ross',short='Michigan Ross',site='https://michiganross.umich.edu/',route='us-direct',main='mba',
 courses=[c('mscm','Supply Chain',5,'Master of Supply Chain Management'),c('mm','Management',1,'Master of Management'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.5),gmat=dict(r=[645,725]),greV=dict(r=[154,166]),greQ=dict(r=[154,170]),eng=dict(ielts=7,toeflNew=5,note=''),work=dict(r=[3,9]),note='These are class numbers, not minimums.',src='michiganross.umich.edu, Dec 2026')),
  'Master of Accounting','Master of Business Analytics','Weekend MBA','Online MBA','Executive MBA','Global MBA','Bachelor of Business Administration','PhD'],
 career=offers(2026,88,[['Consulting','39.5%'],['Technology','17.7%'],['Finance','13.3%']],'michiganross.umich.edu, Dec 2026'),
 aid=dict(s='Merit and need',t='Every MBA applicant is considered for merit scholarships, with no separate form. Some other awards are based on need.'),
 dates=dict(intake='Fall 2027',url='https://michiganross.umich.edu/graduate/full-time-mba/admissions',tz=ET,rounds=['2026-09-08 23:59','2027-01-04 23:59','2027-03-29 23:59']))

S('escp-business-school',short='ESCP',site='https://escp.eu/',route='gen-pg',main='mba',
 courses=[c('marketing','Marketing',4),c('mim','Management',1,'Master in Management',dict(eng=dict(ielts=6.5,toeflNew=4.5,hard=1,note=''),note='ESCP accepts the CAT, GMAT, GRE or TAGE MAGE, with no minimum score.',src='escp.eu, Dec 2026')),
  c('analytics','Business Analytics',3),c('finance','Finance',2,'MSc in Finance'),
  c('mba','MBA',0,'MBA in International Management',dict(eng=dict(ielts=7,toefl=100,hard=1,note=''),work=dict(min=2),note='You need 2 years of work after a 4-year degree, or 3 years after a 3-year degree.',src='escp.eu, Dec 2026')),
  'MSc in Marketing and Creativity','MSc in Marketing and Digital Media','MSc in Marketing and Communication','MSc in Business Analytics and AI','MSc in Strategy and Digital Business','MSc in Luxury Management','MSc in Real Estate','MSc in International Business and Diplomacy','MSc in Innovation and Entrepreneurship','MSc in Hospitality and Tourism Management','MSc in Energy Management','MSc in International Sustainability Management','Bachelor in Management'],
 aid=dict(s='Based on merit',t='ESCP gives merit scholarships to MBA students. The current list is on its website.'),
 dates=dict(intake='September 2027',url='https://escp.eu/programmes/MBA-in-international-management',rounds=['2026-10-15','2026-11-05','2026-11-26','2027-01-07','2027-01-28','2027-02-25']))

S('penn-wharton',short='Wharton',site='https://www.wharton.upenn.edu/',route='us-direct',
 courses=[c('mba','MBA',0,fit=dict(gpa=dict(avg4=3.7),gmat=dict(avg=685),greV=dict(avg=163),greQ=dict(avg=163),work=dict(avg=5),note='Wharton has no minimum GMAT, GRE or work experience.',src='mba.wharton.upenn.edu, Dec 2026')),
  'MBA in Health Care Management','Lauder MBA/MA in International Studies','Carey JD/MBA','MS in Quantitative Finance','Undergraduate Program (BS in Economics)','Huntsman Program (International Studies and Business)','Jerome Fisher Program (Management and Technology)','Vagelos Program (Life Sciences and Management)','PhD'],
 career=offers(2026,90,[['Finance','43%'],['Consulting','21%'],['Technology','16%']],'Wharton report via Clear Admit, Dec 2026'),
 aid=dict(s='Based on merit',t='Wharton Fellowships are based on merit. Every admitted student is considered, with no separate form.'),
 dates=dict(intake='Fall 2027',url='https://mba.wharton.upenn.edu/application-timeline-deadlines/',tz=ET,rounds=['2026-09-08 17:00','2027-01-05 17:00','2027-03-31 17:00']))

CAMI={'10':7.3,'100':70,'h10':'.','h100':'.','src':"Cambridge's guide for a 2:1 from India"}
S('cambridge-judge',short='Cambridge Judge',site='https://www.jbs.cam.ac.uk/',route='uk-rg',main='mba',
 courses=[c('mfin','Finance',2,'Master of Finance',dict(gpa=CAMI,eng=dict(ielts=7,toeflNew=5.5,hard=1,note='Cambridge also needs 7.0 in IELTS speaking, listening and writing, and 6.5 in reading.'),work=dict(min=2),note='A GMAT or GRE is optional. Your work must be in finance, and Cambridge asks for a high 2:1, so aim above the marks shown.',src='jbs.cam.ac.uk and cam.ac.uk, Dec 2026')),
  c('mba','MBA',0,fit=dict(gpa=CAMI,gmat=dict(avg=635),gmatOld=dict(avg=710),work=dict(min=2),engNote='You need an English test taken in the 2 years before the course starts.',note='A GMAT or GRE is a must, but there is no minimum score.',src='jbs.cam.ac.uk and cam.ac.uk, Dec 2026')),
  'MPhil in Management','MPhil in Finance','MPhil in Technology Policy','MPhil in Innovation, Strategy and Organisation','MPhil in Strategy, Marketing, Operations and Organisational Behaviour','Master of Research in Management','MSt in Entrepreneurship','MSt in Social Innovation','Executive Master of Accounting','Executive MBA','Management Studies (undergraduate)','PhD'],
 career=offers('2024/25',82,[['Industry','55%'],['Finance','23%'],['Consulting','19%']],'jbs.cam.ac.uk, Dec 2026','within 4 months'),
 aid=dict(s='Very competitive',t='Cambridge Judge has scholarships and merit bursaries for MBA students. They reward outstanding and varied achievements.'),
 dates=dict(intake='September 2027',url='https://www.jbs.cam.ac.uk/masters-degrees/mba/apply/',rounds=['2026-08-24','2026-10-05','2027-01-04','2027-03-22','2027-05-04','2027-06-07']))

S('cems',short='CEMS',site='https://cems.org/',route='gen-pg',
 courses=[c('mim','Management',1,'CEMS Master in International Management',dict(gmat=dict(min=555),gmatOld=dict(min=600),eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note=''),note='The GMAT is needed only if your own school asks for it.',src='cems.org, Dec 2026'))],
 facts='CEMS is a group of business schools, not one campus. You first join a master\'s at a member school, then apply for CEMS through that school, so each school sets its own dates. You need three languages by graduation.',src='cems.org, Dec 2026')

S('essec-centralesupelec',short='ESSEC / CentraleSupélec',site='https://www.essec.edu/en/program/master-data-sciences-business-analytics/',route='gen-pg',mainName='Data Sciences and Business AI',
 courses=[c('dsbai','Business Analytics',3,'Data Sciences and Business AI',dict(eng=dict(ielts=6.5,toefl=95,toeflNew=5,hard=1,note='No English test is needed if you studied fully in English for at least 3 years at college.'),note='The two schools teach this course together. A GMAT, GRE or TAGE MAGE is a must, but they publish no minimum score.',src='essec.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.essec.edu/en/program/master-data-sciences-business-analytics/',tz=PA,rounds=['2026-10-14 12:00','2027-01-06 12:00','2027-02-17 12:00','2027-04-26 12:00']))

S('insead',short='INSEAD',site='https://www.insead.edu/',route='gen-pg',main='mba',
 courses=[c('mim','Management',1,'Master in Management'),
  c('mba','MBA',0,fit=dict(work=dict(avg=6),workNote='',engNote='INSEAD needs proof of English. A counsellor checks the accepted tests and scores for you.',note='INSEAD sets no minimum GMAT. It recommends at least 80 in Verbal, 80 in Quant and 77 in Data Insights, or the 80th percentile in the GRE.',src='insead.edu, Dec 2026')),
  'Master in Finance','Global Executive MBA','Tsinghua-INSEAD Executive MBA','Executive Master in Finance','Executive Master in Change','PhD in Management'],
 career=dict(s='81% got offers',big='81%',t='of 2025 MBA graduates had an offer within 3 months',by=[['Consulting','50%'],['Tech, media','18%'],['Corporate','17%']],src='insead.edu, Dec 2026'),
 aid=dict(s='38% got one',t='38% of the 2026 MBA classes got a scholarship. INSEAD has more than 170 scholarship funds for MBA students.'),
 dates=dict(intake='August 2027',url='https://www.insead.edu/master-programmes/master-business-administration/admissions',rounds=['2026-09-15','2026-11-03','2027-01-19','2027-03-09']))

S('columbia-business-school',short='Columbia',site='https://business.columbia.edu/',route='us-direct',main='mba',
 courses=[c('msm','Marketing',4,'MS in Marketing Science',dict(gpa=dict(avg4=3.86),gmatOld=dict(avg=740),greV=dict(avg=162),greQ=dict(avg=168),note='A GMAT or GRE is a must. These averages are from the 2023 class.',src='business.columbia.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics'),
  c('msfe','Finance',2,'MS in Financial Economics',dict(gpa=dict(avg4=3.8),greV=dict(avg=160),greQ=dict(avg=169),note='A GMAT or GRE is a must. These averages are from the 2023 class.',src='business.columbia.edu, Dec 2026')),
  c('mba','MBA',0,fit=dict(gpa=dict(avg4=3.6),gmat=dict(avg=690),gmatOld=dict(avg=734),greV=dict(avg=163),greQ=dict(avg=163),work=dict(avg=5),note='Averages are from the class that started in 2025. Its GMAT scores ran from 615 to 805.',src='business.columbia.edu, Dec 2026')),
  'MS in Accounting and Fundamental Analysis','MS in Climate Finance','MS in Management Science and Engineering','MBA dual degrees','Executive MBA','PhD'],
 career=offers(2026,'91.6',[['Finance','35.9%'],['Consulting','30.2%'],['Technology','15.1%']],'Columbia report via Clear Admit, Dec 2026'),
 aid=dict(s='Mostly by need',t='About half of the students who apply for a need-based scholarship get one. You fill in a separate form, and international students can apply.'),
 dates=dict(intake='August 2027',url='https://academics.business.columbia.edu/admissions/mba/options-deadlines',tz=ET,rounds=['2026-09-09 12:00','2027-01-05 12:00','2027-03-29 12:00']))

S('uc-berkeley-haas',short='Berkeley Haas',site='https://haas.berkeley.edu/',route='us-direct',main='mba',
 courses=[c('mfe','Finance',2,'Master of Financial Engineering'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.67,m='median'),gmat=dict(r=[637,725]),gmatOld=dict(r=[669,767]),greV=dict(r=[155,167]),greQ=dict(r=[155,169]),work=dict(r=[3,8]),note='These are numbers from the Class of 2027, not minimums.',src='mba.haas.berkeley.edu, Dec 2026')),
  'Evening and Weekend MBA','MBA for Executives','Undergraduate Business Program','Management, Entrepreneurship and Technology','Life Sciences Business and Entrepreneurship','PhD'],
 career=offers(2026,'85.8',[['Technology','36.2%'],['Consulting','25.9%'],['Finance','14.9%']],'Haas report via Clear Admit, Dec 2026'),
 aid=dict(s='Merit and need',t='Haas gives scholarships for merit and for need. For most of them you are considered automatically when you are admitted.'),
 dates=dict(intake='Fall 2027',url='https://mba.haas.berkeley.edu/admissions',rounds=['2026-09-10','2027-01-07','2027-04-01']))

WE=dict(ielts=7,toeflNew=5,hard=1,note='Warwick also sets a minimum for each part of the test.')
WI={'10':7,'100':70,'low':{'10':6,'100':60},'h10':': 7.0 from private and deemed universities, 6.5 from state and central ones, 6.0 from IITs, NITs and similar.','h100':': 70% from private and deemed universities, 65% from state and central ones, 60% from IITs, NITs and similar.','src':"Warwick's guide for a 2:1 from India"}
WM=lambda n:dict(gpa=WI,eng=WE,note=n,src='wbs.ac.uk and warwick.ac.uk, Dec 2026')
S('warwick-business-school',short='Warwick',site='https://www.wbs.ac.uk/',route='uk-rg',main='mba',
 courses=[c('marketing','Marketing',4),c('management','Management',1,'MSc Management'),
  c('msba','Business Analytics',3,'MSc Business Analytics and AI',WM('Warwick asks for at least a 2:1 degree. It does not ask for a GMAT or GRE.')),
  c('finance','Finance',2,'MSc Finance'),
  c('mba','MBA',0,'Full-time MBA',dict(gmat=dict(avg=615),gmatOld=dict(avg=670),greV=dict(min=160),greQ=dict(min=160),eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note=''),work=dict(min=3),note='The GMAT number is the class average. The GRE number is what Warwick calls competitive.',src='wbs.ac.uk, Dec 2026')),
  c('finance-management','MSc Finance and Management',None,None,WM('Warwick asks for at least a 2:1 degree. A GMAT or GRE is optional.')),
  'MSc Marketing and Strategy','MSc Marketing and Consumer Behaviour','MSc Finance and Economics','MSc Financial Technology','MSc Mathematical Finance','MSc Accounting and Financial Management','MSc International Business','MSc Business with Marketing','MSc Business with Finance','MSc Business with Consulting','MSc Business with Operations Management','MSc Digital and AI Leadership','MSc Innovation and Entrepreneurship'],
 career=dict(s='81% got jobs',big='81%',t='of the full-time MBA Class of 2026 accepted a job within 6 months',by=[],src='wbs.ac.uk, Dec 2026'),
 aid=dict(s='Based on merit',t='Warwick gives MBA scholarships for achievement, impact and leadership. For most of them you pick a category in your application.'),
 dates=dict(intake='September 2027',url='https://www.wbs.ac.uk/courses/mba/full-time/how-to-apply/',rounds=['2026-10-18','2026-11-15','2027-01-10','2027-03-21',('Round 5, last for international','2027-05-30'),'2027-08-01']))

S('northwestern-kellogg',short='Kellogg',site='https://www.kellogg.northwestern.edu/',route='us-direct',main='mba',
 courses=[c('mim','Management',1,'Master in Management'),
  c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.72,m='median'),gmat=dict(r=[645,730]),greV=dict(r=[158,168]),greQ=dict(r=[158,169]),work=dict(avg=5.1),note='Kellogg asks for a GMAT or GRE but sets no minimum score.',src='kellogg.northwestern.edu, Dec 2026')),
  'One-Year MBA','MMM (MBA and MS in Design Innovation)','MBAi (business and AI)','JD-MBA','MD-MBA','Evening and Weekend MBA','Executive MBA','PhD'],
 career=offers(2026,89,[['Consulting','34%'],['Finance','21%'],['Technology','17%']],'Kellogg report via Clear Admit, Dec 2026'),
 aid=dict(s='Merit and need',t='Kellogg gives scholarships for merit or need. Almost all consider you automatically when you are admitted, and some are for international students.'),
 dates=dict(intake='Fall 2027',url='https://www.kellogg.northwestern.edu/admissions/ft-admissions/ft-how-to-apply/',rounds=['2026-09-09','2027-01-06','2027-03-31']))

S('yale-school-of-management',short='Yale',site='https://som.yale.edu/',route='us-direct',main='mba',
 courses=[c('asset','Finance',2,'Master\'s in Asset Management',dict(gmat=dict(r=[659,711]),engNote='',workNote='Not required. About 6 in 10 students joined with none.',note='The GMAT range covers the middle 80% of the class. Those students had a GPA of 3.66 to 3.98 out of 4 at US colleges.',src='som.yale.edu, Dec 2026')),
  c('mba','MBA',0,fit=dict(gpa=dict(avg4=3.72,m='median'),gmat=dict(r=[625,715]),greV=dict(r=[156,169]),greQ=dict(r=[157,170]),work=dict(avg=5),engNote='Yale does not ask MBA applicants for an English test.',note='These are class numbers, not minimums.',src='som.yale.edu, Dec 2026')),
  'Master of Advanced Management','Master\'s in Global Business and Society','Master\'s in Systemic Risk','Master\'s in Technology Management','Master\'s in Public Education Management','Silver Scholars (MBA straight after college)','MBA joint degrees','MBA for Executives','PhD'],
 career=offers(2026,'86.1',[['Consulting','42.1%'],['Technology','12.7%'],['Inv. banking','11%']],'som.yale.edu, Dec 2026'),
 aid=dict(s='Mostly by merit',t='Most Yale scholarships are based on merit, with a short form after you are admitted. One scholarship, Global Leaders from India, needs no separate form.'),
 dates=dict(intake='Fall 2027',url='https://som.yale.edu/programs/mba/admissions/application-information',rounds=['2026-09-15','2027-01-06','2027-04-07']))
