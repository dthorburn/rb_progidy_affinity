library(data.table)
library(ggplot2)
library(dplyr)

dat <- fread("C:/Users/miles/Documents/Resurrect_Bio/Projects/08_platform_development/prodigy_affinity/affinity_est/dist_3/prodigy_affinity_20251113.csv")
dat <- fread("C:/Users/miles/Documents/Resurrect_Bio/Projects/08_platform_development/prodigy_affinity/affinity_est/dist_5/prodigy_affinity_20251113.csv")
dat

ggplot(dat, aes(x = sample, y = binding_affinity, colour = as.factor(model_rank))) +
    geom_point(size = 5) +
    theme_minimal(base_size = 20) +
    theme(axis.text.x = element_text(angle = 90, vjust = 0.5, hjust=1), legend.position = "none") +
    labs(x = "Sample ID", y = "Binding Affinity (Lower is Stronger)")



ggplot(dat, aes(y = sample, x = binding_affinity, colour = as.factor(model_rank))) +
    geom_point(size = 5) +
    theme_minimal(base_size = 20) +
    theme(legend.position = "bottom") +
    labs(y = "Sample ID", x = "Binding Affinity (Lower is Stronger)", colour = "Model Rank")
x11()
ggplot(dat, aes(y = sample, x = num_contacts, colour = as.factor(model_rank))) +
    geom_point(size = 5) +
    theme_minimal(base_size = 20) +
    theme(legend.position = "bottom") +
    labs(y = "Sample ID", x = "Number of Contacts", colour = "Model Rank")
x11()
ggplot(dat, aes(y = sample, x = charged_charged, colour = as.factor(model_rank))) +
    geom_point(size = 5) +
    theme_minimal(base_size = 20) +
    theme(legend.position = "bottom") +
    labs(y = "Sample ID", colour = "Model Rank")
x11()
ggplot(dat, aes(y = sample, x = charged_polar, colour = as.factor(model_rank))) +
    geom_point(size = 5) +
    theme_minimal(base_size = 20) +
    theme(legend.position = "bottom") +
    labs(y = "Sample ID", colour = "Model Rank")
x11()
ggplot(dat, aes(y = sample, x = dissociation_constant, colour = as.factor(model_rank))) +
    geom_point(size = 5) +
    theme_minimal(base_size = 20) +
    theme(legend.position = "bottom") +
    labs(y = "Sample ID", colour = "Model Rank")
