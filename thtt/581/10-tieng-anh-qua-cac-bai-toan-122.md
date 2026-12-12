---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 122 – Bài dịch số 120"
slug: "tieng-anh-qua-cac-bai-toan-122"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
issue: 581
month: 11
year: 2025
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/581/tieng-anh-qua-cac-bai-toan-122/
---

## Bài số 122

**Problem.** *Consider the Pascal triangle:*

$$\begin{array}{ccccccccc}
 & & & & 1 & & & & \\
 & & & 1 & & 1 & & & \\
 & & 1 & & 2 & & 1 & & \\
 & 1 & & 3 & & 3 & & 1 & \\
1 & & 4 & & 6 & & 4 & & 1
\end{array}$$

*If we push the numbers in each line together to form the new numbers, what will we get and why?*

**Solution.** If we push the numbers in each line together we will get the sequence $$1, 11, 121, 1331, 14641, \dots$$

This is the power sequence of $$11$$: $$11^0, 11^1, 11^2, 11^3, 11^4, \dots$$

We know that the Pascal triangle consists of the coefficients of Newton binomial expansions. Consider the concrete expansion:

$$(10+1)^3 = 1 \cdot 10^3 + 3 \cdot 10^2 + 3 \cdot 10^1 + 1 \cdot 10^0 = 1331.$$

Hence we can see the numbers in the $$n$$-th line in the Pascal triangle correspond to the coefficient of $$10^i$$ in the expansion of $$(10+1)^n$$. Therefore we will get the power sequence of $$11$$.

*Remark:* This problem is proposed by teacher Nghiêm Xuân Lực, Thang Long High School, 44 Ta Quang Buu, Bach Mai, Hanoi.

### Từ vựng / Kí hiệu

- *Pascal triangle*: tam giác Pascal (tam giác số, có quy luật)
- *power sequence*: dãy lũy thừa
- *coefficient*: hệ số
- *Newton binomial expansion*: khai triển nhị thức Newton
- *correspond*: tương ứng

— *Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

## Bài dịch số 120

**Bài toán.** *Mỗi học sinh của lớp 12A là bạn của đúng $$7$$ học sinh lớp 12B, và mỗi học sinh lớp 12B là bạn của đúng $$6$$ học sinh lớp 12A. Biết rằng tổng số học sinh của hai lớp là $$65$$, hãy tính số học sinh của mỗi lớp.*

**Lời giải.** Giả sử lớp 12A có $$m$$ học sinh và lớp 12B có $$n$$ học sinh. Xét ma trận $$M$$ kích thước $$m \times n$$ (một bảng hình chữ nhật gồm $$m$$ hàng và $$n$$ cột). Ký hiệu $$a_{ij}$$ là phần tử ở hàng thứ $$i$$ và cột thứ $$j$$. Ta quy ước:

$$a_{ij} = \begin{cases} 1 & \text{nếu học sinh thứ } i \text{ của lớp 12A và học sinh thứ } j \text{ của lớp 12B là bạn của nhau,} \\ 0 & \text{nếu ngược lại.} \end{cases}$$

Theo giả thiết, trong mỗi hàng của ma trận có đúng $$7$$ số $$1$$ (vì mỗi học sinh lớp 12A là bạn của đúng $$7$$ học sinh lớp 12B), và trong mỗi cột có đúng $$6$$ số $$1$$ (vì mỗi học sinh lớp 12B là bạn của đúng $$6$$ học sinh lớp 12A). Vì vậy $$7m = 6n$$ $$(1)$$. Mặt khác, tổng số học sinh là $$m + n = 65$$ $$(2)$$. Từ $$(1)$$ và $$(2)$$, ta tìm được $$m = 30$$ và $$n = 35$$.

*Chú thích.* Bài toán này được đề xuất bởi thầy Nguyễn Mạnh Quyền, Trường THPT chuyên Nguyễn Chí Thanh, Đắk Nông. — *Như Hoàng (Hà Nội)*
