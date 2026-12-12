---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 120 – Bài dịch số 118"
slug: "tieng-anh-qua-cac-bai-toan-120"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
issue: 579
month: 9
year: 2025
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/579/tieng-anh-qua-cac-bai-toan-120/
---

## Bài số 120

**Problem.** *Each student of class 12A is a friend of exactly 7 students of class 12B, and each student of class 12B is a friend of exactly 6 students of class 12A. Given that the total number of students in the two classes is 65, calculate the number of students in each class.*

**Solution.** Suppose class 12A has $$m$$ students and class 12B has $$n$$ students. Consider an $$m \times n$$ matrix $$M = (a_{ij})$$, where $$a_{ij} = 1$$ if the $$i^{\text{th}}$$ student of 12A and the $$j^{\text{th}}$$ student of 12B are friends, and $$a_{ij} = 0$$ otherwise.

Counting the number of $$1$$s by rows and by columns yields $$7m = 6n$$ (1). Combined with $$m + n = 65$$ (2), we obtain $$m = 30$$ and $$n = 35$$.

*Remark:* Proposed by teacher Nguyễn Mạnh Quyền (THPT chuyên Nguyễn Chí Thanh, Đắk Nông).

**Từ vựng / Kí hiệu:**
- *matrix*: ma trận (bảng chữ nhật gồm các số)
- *row*: hàng
- *column*: cột

*Người giới thiệu:* Nguyễn Phú Hoàng Lan (Trường ĐH Giáo dục, ĐHQG Hà Nội).

## Bài dịch số 118

**Bài toán.** *Tìm tất cả các số thực $$x$$ sao cho $$10^x + 11^x + 12^x = 13^x + 14^x$$.*

**Lời giải.** Dễ thấy $$x = 2$$ là một nghiệm. Chia hai vế cho $$13^x$$:

$$\left(\frac{10}{13}\right)^x + \left(\frac{11}{13}\right)^x + \left(\frac{12}{13}\right)^x = 1 + \left(\frac{14}{13}\right)^x.$$

Vế trái là hàm số nghịch biến theo $$x$$, còn vế phải là hàm số đồng biến theo $$x$$, nên phương trình có nhiều nhất một nghiệm. Vậy $$x = 2$$ là nghiệm duy nhất.

*Bình luận:* Tổng quát hơn, $$a^2 + (a + 1)^2 + \cdots + (a + k)^2 = (a + k + 1)^2 + (a + k + 2)^2 + \cdots + (a + 2k)^2$$ với $$a = k(2k + 1)$$, $$k \in \mathbb{N}$$. *(Trích 101 bài toán đại số của T. Andreescu và Z. Feng.)*

*Người phụ trách:* Như Hoàng (Hà Nội).
