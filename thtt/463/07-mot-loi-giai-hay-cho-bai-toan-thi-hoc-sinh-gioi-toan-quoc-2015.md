---
layout: thtt_article
title: "Một lời giải hay cho bài toán thi học sinh giỏi toàn quốc 2015"
slug: "07-mot-loi-giai-hay-cho-bai-toan-thi-hoc-sinh-gioi-toan-quoc-2015"
section: "Bạn đọc tìm tòi"
author: "Vũ Đình Hòa (GV ĐHSP Hà Nội)"
issue: 463
month: "01"
year: 2016
magazine_pages: "12"
pages: "12"
lang: vi
permalink: /thtt/463/07-mot-loi-giai-hay-cho-bai-toan-thi-hoc-sinh-gioi-toan-quoc-2015/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-bandoc-timtoi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kỳ thi học sinh giỏi toàn quốc 2015 có bài toán như sau:

**1.** *Cho $a$ là một số thực không âm và $u_n$ là dãy số xác định bởi:*

$$u_1 = 3,\quad u_{n+1} = \frac{1}{2} u_n + \frac{n^2}{4n^2 + a}\sqrt{u_n^2 + 3} \quad \text{với mọi } n \ge 1.$$

*a) Với $a = 0$ chứng minh rằng dãy số có giới hạn hữu hạn và tìm giới hạn đó.*

*b) Với mọi $a \in [0, 1]$ chứng minh rằng dãy số có giới hạn hữu hạn.*

Sau đây xin giới thiệu với các bạn một lời giải khá ngắn gọn, giải bài toán trên cho các trường hợp $a \notin [0, 1]$. Ta phát biểu lại bài toán:

**2.** *Cho $a$ là một số thực không âm và $u_n$ là dãy số xác định bởi:*

$$u_1 = 3,\quad u_{n+1} = \frac{1}{2} u_n + \frac{n^2}{4n^2 + a}\sqrt{u_n^2 + 3} \quad \text{với mọi } n \ge 1.$$

*Chứng minh rằng dãy số có giới hạn $1$ khi $a \ge 0$.*

**Lời giải.** Ta giải bài toán qua những bước sau:

**a)** Ta chứng minh dãy số bị chặn trên và chặn dưới: $0 \le u_n \le 3$.

Dễ thấy $u_n \ge 0$ cho mọi $n$. Sử dụng bất đẳng thức hiển nhiên $\dfrac{n^2}{4n^2 + a} \le \dfrac{1}{4}$ ta thấy dễ dàng $u_n \le 3$ bằng qui nạp.

**b)** Ta chứng minh dãy số có giới hạn $u \ge 0$.

Nếu dãy số $u_n$ không tăng thì nó có giới hạn, do nó bị chặn dưới bởi $0$. Nếu có $n$ sao cho $u_n \le u_{n+1}$ thì với nhận xét là 3 dãy $\dfrac{1}{2}$; $\dfrac{n^2}{4n^2 + a}$ và $\sqrt{u_n^2 + 3}$ đều là dãy không giảm, cho nên từ giá trị $n$ này, dãy số $u_n$ tăng. Do $u_n$ bị chặn trên bởi $3$, cho nên nó có giới hạn.

**c)** Giải phương trình $u = \dfrac{1}{2}u + \dfrac{1}{4}\sqrt{u^2 + 3}$ tìm nghiệm $u \ge 0$.

Bạn đọc có thể dễ dàng giải ra nghiệm $u = 1$.

Tóm lại dãy số $u_n$ đã cho có giới hạn $1$ cho mọi $a \ge 0$.
