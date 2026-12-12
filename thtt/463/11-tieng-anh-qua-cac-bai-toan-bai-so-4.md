---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 4 & Bài dịch số 1"
slug: "11-tieng-anh-qua-cac-bai-toan-bai-so-4"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 463
month: "01"
year: 2016
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/463/11-tieng-anh-qua-cac-bai-toan-bai-so-4/
---

## Bài số 4

**Problem:** *Prove that the sequence $\{A_n\}$ ($n = 1, 2, 3\dots$), where $A_n = 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$, tends to positive infinity.*

**Solution:** Consider the following subsequence $\{A_{2^m}\}$ ($m = 1, 2, 3\dots$). We have

$$A_2 = 1 + \frac{1}{2},\quad A_4 = 1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) > 1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) = 1 + \frac{2}{2},$$

$$A_8 = 1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) + \left(\frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8}\right) > 1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) + \left(\frac{1}{8} + \frac{1}{8} + \frac{1}{8} + \frac{1}{8}\right) = 1 + \frac{3}{2}, \dots$$

By grouping the terms in this way, we can easily see that $A_{2^m} > 1 + \dfrac{m}{2}$. Hence the subsequence $\{A_{2^m}\}$ tends to positive infinity. But the given sequence is an increasing positive sequence, it tends to positive infinity too.

**Remark:** The idea of the above proof was due to Nicole Oresme (French, about 1323 – 1382). The interested readers can find his biography in the following link: `http://www.nicole-oresme.com/seiten/oresme-biography.html`

### Từ vựng

| Từ tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| sequence | dãy số |
| tend to | tiến tới |
| positive infinity | dương vô cùng |
| subsequence | dãy con |
| group | nhóm lại (động từ) |
| term | số hạng |
| increasing | tăng |
| due to | là của, do |
| biography | tiểu sử |

*Hạn gửi bài dịch: Muộn nhất là hai tháng sau khi đăng bài.*

## Bài dịch số 1

**Bài toán.** *Cho $A = \{1, 2, \dots, n\}$ và đặt $P(A)$ là tập hợp gồm tất cả các tập con của $A$. Tìm số phần tử của tập $P(A)$?*

**Lời giải.** Gọi $S$ là tập gồm các dãy nhị phân có độ dài $n$. Ta xây dựng một tương ứng $1 - 1$ giữa $P(A)$ và $S$ như sau. Với mỗi $B = \{i_1, \dots, i_s\} \in P(A)$, $1 \le i_1 < \dots < i_s \le n$, ta đặt tương ứng $B$ với dãy nhị phân $b_1 b_2 \dots b_n$ trong đó $b_i = 1$ khi và chỉ khi $i \in B$. Ví dụ, trong trường hợp $n = 4$, ta có $\emptyset \leftrightarrow 0000$, $\{1, 2, 4\} \leftrightarrow 1101, \dots$ Không khó để thấy rằng tương ứng (ánh xạ) như vậy là một song ánh từ $P(A)$ đến $S$. Vậy, số phần tử của tập $P(A)$ bằng số các dãy nhị phân độ dài $n$ và do đó bằng $2^n$.

*Nhận xét.* Các bạn tham gia chuyên mục nói chung đều hiểu và dịch rõ nội dung của bài toán. *(Các bạn có bài dịch tốt hơn cả ở Hà Nội, Hải Dương, Nam Định, Ninh Thuận, Gia Lai, Vĩnh Long).* — **TH&amp;TT**
