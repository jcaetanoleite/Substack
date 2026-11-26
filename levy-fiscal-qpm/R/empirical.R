# Independent LP and recursive SVAR point estimates, run from project directory.
stopifnot(requireNamespace('sandwich',quietly=TRUE),requireNamespace('vars',quietly=TRUE))
dir.create('output/tables',recursive=TRUE,showWarnings=FALSE)
d <- read.csv('data/final/quarterly.csv'); d <- d[d$quarter <= '2025Q4',]
lagv <- function(x,k) if(k==0) x else c(rep(NA_real_,k),head(x,-k))
leadv <- function(x,k) if(k==0) x else c(tail(x,-k),rep(NA_real_,k))
for(k in 2:4) d[[paste0('q',k)]] <- as.integer(substr(d$quarter,6,6)==k)
cv <- grep('^202[01]Q',d$quarter); for(k in cv) d[[paste0('d',d$quarter[k])]] <- as.integer(seq_len(nrow(d))==k)
base <- c('gov','gdp','ipca','fx_growth','rate_change','inv'); external <- c('oil_growth','us_change','q2','q3','q4'); covids <- paste0('d',d$quarter[cv]); ys <- c('ipca','fx_growth','rate_change','inv','gdp','debt_change','interest_change','net_debt_change'); rows <- list(); sv <- list()
for(shock in c('gov','deficit_change','primary_q')) for(sample in c('all','pre_covid','covid_controls')) for(p in c(2,4)) {
  x <- d[,c(shock,external,if(sample=='covid_controls') covids)]
  for(v in unique(c(base,shock))) for(k in seq_len(p)) x[[paste0(v,'_L',k)]] <- lagv(d[[v]],k)
  for(y in ys) for(h in 0:8) {
    z <- d[[y]]; if(y %in% c('ipca','inv','gdp')) z <- 100*log1p(z/100)
    dat <- data.frame(y=Reduce('+',lapply(0:h,function(k) leadv(z,k))),x,check.names=FALSE)
    if(sample=='pre_covid') dat <- dat[seq_len(max(which(d$quarter=='2019Q4'))-h),]
    dat <- na.omit(dat); if(nrow(dat)<=ncol(dat)+10) next
    fit <- lm(y~.,data=dat); vc <- sandwich::NeweyWest(fit,lag=max(4,h+1),prewhite=FALSE,adjust=TRUE)
    b <- coef(fit)[shock]; se <- sqrt(vc[shock,shock]); crit <- qt(.975,df.residual(fit)); rows[[length(rows)+1]] <- data.frame(shock,sample,lags=p,outcome=y,h,n=nobs(fit),beta=b,se,lo95=b-crit*se,hi95=b+crit*se)
  }
}
write.csv(do.call(rbind,rows),'output/tables/R_lp.csv',row.names=FALSE)
for(sample in c('all','pre_covid','covid_controls')) for(ordering in c('fiscal_first','activity_first')) for(p in c(2,4)) {
  ord <- if(ordering=='fiscal_first') base else c('gdp','ipca','gov','fx_growth','rate_change','inv')
  a <- d; for(v in c('gov','gdp','inv','ipca')) a[[v]] <- 100*log1p(a[[v]]/100)
  ex <- c(external,if(sample=='covid_controls') covids); a <- a[complete.cases(a[,c(ord,ex)]),]; if(sample=='pre_covid') a <- a[a$quarter<='2019Q4',]
  fit <- vars::VAR(a[,ord],p=p,type='const',exogen=as.matrix(a[,ex])); if(any(vars::roots(fit)>=1)) next
  ir <- vars::irf(fit,impulse='gov',n.ahead=8,ortho=TRUE,cumulative=TRUE,boot=FALSE)$irf$gov; ir <- ir/ir[1,'gov']
  for(y in ord) sv[[length(sv)+1]] <- data.frame(sample,ordering,lags=p,outcome=y,h=0:8,beta=ir[,y])
}
write.csv(do.call(rbind,sv),'output/tables/R_svar_point.csv',row.names=FALSE)
