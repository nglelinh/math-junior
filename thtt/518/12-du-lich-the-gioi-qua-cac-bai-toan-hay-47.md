---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài 47 & Đề bài 49"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-47"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 518
month: 8
year: 2020
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/518/12-du-lich-the-gioi-qua-cac-bai-toan-hay-47/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Dưới đây là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 516, T6.2020.

## BÀI 47 (Olympic Poland 2009)

*Cho ba số thực dương $a, b, c$ và $n \in \mathbb{N}^*$. Chứng minh rằng:*
$$\frac{a^{n + 1}}{b + c} + \frac{b^{n + 1}}{c + a} + \frac{c^{n + 1}}{a + b} \ge \left(\frac{a^n}{b + c} + \frac{b^n}{c + a} + \frac{c^n}{a + b}\right)\sqrt[n]{\frac{a^n + b^n + c^n}{3}}.$$

**Lời giải.** Đặt $S = \sqrt[n]{\frac{a^n + b^n + c^n}{3}}$, bài toán cần chứng minh tương đương với
$$\frac{a^{n + 1} - a^n S}{b + c} + \frac{b^{n + 1} - b^n S}{c + a} + \frac{c^{n + 1} - c^n S}{a + b} \ge 0 \quad (*).$$
Bài toán đề ra và $(*)$ đều là BĐT đối xứng. Không mất tính tổng quát giả sử: $a \ge b \ge c > 0$. Khi đó:
$$a^{n + 1} - a^n \sqrt[n]{\frac{a^n + b^n + c^n}{3}} \ge 0, \qquad c^{n + 1} - c^n \sqrt[n]{\frac{a^n + b^n + c^n}{3}} \le 0,$$
$$0 < b + c \le c + a \le a + b.$$
Suy ra:
$$\frac{a^{n + 1} - a^n S}{b + c} \ge \frac{a^{n + 1} - a^n S}{c + a} \quad (1);$$
$$\frac{b^{n + 1} - b^n S}{c + a} = \frac{b^{n + 1} - b^n S}{c + a} \quad (2); \qquad \frac{c^{n + 1} - c^n S}{a + b} \ge \frac{c^{n + 1} - c^n S}{c + a} \quad (3).$$
Cộng vế với vế của $(1), (2), (3)$ thì
$$\text{VT}(*) \ge \frac{(a^{n + 1} - a^n S) + (b^{n + 1} - b^n S) + (c^{n + 1} - c^n S)}{c + a}.$$
Đến đây BĐT $(*)$ sẽ được chứng minh nếu ta chứng minh được:
$$(a^{n + 1} - a^n S) + (b^{n + 1} - b^n S) + (c^{n + 1} - c^n S) \ge 0$$
hay
$$a^{n + 1} + b^{n + 1} + c^{n + 1} \ge (a^n + b^n + c^n)\sqrt[n]{\frac{a^n + b^n + c^n}{3}}.$$
Nhưng BĐT này đúng vì nó chính là BĐT trung bình lũy thừa
$$\sqrt[n + 1]{\frac{a^{n + 1} + b^{n + 1} + c^{n + 1}}{3}} \ge \sqrt[n]{\frac{a^n + b^n + c^n}{3}}.$$
Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} b + c = c + a = a + b \\ (a^{n + 1} - a^n S) + (b^{n + 1} - b^n S) + (c^{n + 1} - c^n S) = 0 \end{cases} \Leftrightarrow a = b = c.$$
Bài toán được chứng minh.

**Nhận xét.**

1) Ngoài cách giải nêu trên, bạn *Ngô Văn Thái*, người giới thiệu bài toán cũng đưa ra nhận xét: Với cách giải tương tự, ta cũng giải được hai bài toán khó sau:
   - a) *Cho ba số thực dương $a, b, c$ và $n \in \mathbb{N}^*$, $\alpha \ge 0$. Chứng minh rằng:*
   $$\frac{a^{n + 1}}{b^\alpha + c^\alpha} + \frac{b^{n + 1}}{c^\alpha + a^\alpha} + \frac{c^{n + 1}}{a^\alpha + b^\alpha} \ge \left(\frac{a^n}{b^\alpha + c^\alpha} + \frac{b^n}{c^\alpha + a^\alpha} + \frac{c^n}{a^\alpha + b^\alpha}\right)\sqrt[n]{\frac{a^n + b^n + c^n}{3}}.$$
   - b) *Cho ba số thực dương $a, b, c$ và $n \in \mathbb{N}^*$, $\alpha \ge 1$. Chứng minh rằng:*
   $$\frac{a^{n + 1}}{(b + c)^\alpha} + \frac{b^{n + 1}}{(c + a)^\alpha} + \frac{c^{n + 1}}{(a + b)^\alpha} \ge \left[\frac{a^n}{(b + c)^\alpha} + \frac{b^n}{(c + a)^\alpha} + \frac{c^n}{(a + b)^\alpha}\right]\sqrt[n]{\frac{a^n + b^n + c^n}{3}}.$$
2) Bạn *Phan Trung Kiên* (10T1, THPT chuyên Lê Quý Đôn, Bà Rịa – Vũng Tàu) sử dụng BĐT Hölder cũng cho một lời giải gọn gàng. Các bạn *Đặng Hoàng Duy* (Quảng Bình) và *Nguyễn Hùng Cường* (Bình Định) cũng có lời giải đúng.

*NHƯ HOÀNG (Hà Nội)*

## BÀI TẬP ĐỀ NGHỊ

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.9.2020.*

**BÀI 49.** *Cho $m, n$ là hai số nguyên dương nguyên tố cùng nhau. Tìm ước chung lớn nhất của $5^m + 7^m$ và $5^n + 7^n$.*

*KHÁNH HỮU (Hà Nội)*
