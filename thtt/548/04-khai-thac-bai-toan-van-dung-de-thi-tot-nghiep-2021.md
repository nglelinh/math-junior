---
layout: thtt_article
title: "Khai thác bài toán vận dụng trong đề thi tốt nghiệp năm 2021"
slug: "04-khai-thac-bai-toan-van-dung-de-thi-tot-nghiep-2021"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Đào Văn Trung (GV THPT Huỳnh Thúc Kháng, Nghệ An)"
issue: 548
month: 2
year: 2023
magazine_pages: "14–16"
pages: "14–16"
lang: vi
permalink: /thtt/548/04-khai-thac-bai-toan-van-dung-de-thi-tot-nghiep-2021/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Trong đề thi tốt nghiệp THPT những năm gần đây, những câu Vận dụng phần hàm số tương đối hay và khó. Trong bài viết này tôi xin trình bày một vài phương pháp cụ thể để giải chúng.

## 1. Lý thuyết cơ bản
- $(f(u(x)))' = u'_x \cdot f'_u$.
- $(|u|)' = (\sqrt{u^2})' = \dfrac{u'u}{|u|}$ ($u \ne 0$).
- $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$ ($v \ne 0$); $(uv)' = u'v + uv'$.

## 2. Một số thí dụ

**Thí dụ 1.** *Cho hàm số $y = f(x)$ luôn liên tục và có đạo hàm $f'(x) = (x - 1)(x - 2)^2,\ \forall x \in \mathbb{R}$. Hàm số $g(x) = f(x^3 - 27x + 1)$ có bao nhiêu điểm cực trị?*

**Lời giải.** $f'(x) = 0 \Leftrightarrow x = 1$ (nghiệm đơn) hoặc $x = 2$ (nghiệm kép). Ta có $g'(x) = (3x^2 - 27)f'(x^3 - 27x + 1) = 0$ đổi dấu tại $3x^2 - 27 = 0 \Leftrightarrow x = \pm 3$ và $x^3 - 27x + 1 = 1 \Leftrightarrow x \in \{0; \pm 3\sqrt{3}\}$. Hàm số có $5$ điểm cực trị.

**Thí dụ 2 (Đề TNTHPT, 2021).** *Cho hàm số $y = f(x)$ luôn liên tục và có đạo hàm $f'(x) = (x - 7)(x^2 - 9),\ \forall x \in \mathbb{R}$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $g(x) = f(|x^3 + 5x| + m)$ có ít nhất $3$ điểm cực trị?*

**Lời giải.** $f'(x) = 0 \Leftrightarrow x \in \{-3; 3; 7\}$ (ba nghiệm đơn). Ta có $g'(x) = \dfrac{(x^3 + 5x)(3x^2 + 5)}{|x^3 + 5x|} f'(|x^3 + 5x| + m)$. Tại $x = 0$, $g'(x)$ không tồn tại và đổi dấu nên $x = 0$ là một điểm cực trị. Xét $h(x) = |x^3 + 5x|$: $h'(x) < 0$ khi $x < 0$ và $h'(x) > 0$ khi $x > 0$, nên $h(x)$ giảm từ $+\infty$ về $0$ rồi tăng lên $+\infty$. Để $g(x)$ có ít nhất $3$ điểm cực trị thì ít nhất một trong các phương trình $h(x) = 7 - m,\ 3 - m,\ -3 - m$ có $2$ nghiệm phân biệt, tức $7 - m > 0 \Leftrightarrow m < 7$. Vậy $m \in \{1; 2; 3; 4; 5; 6\}$.

**Thí dụ 3.** *Cho hàm số $f(x) = (e^x + 2^x)(\sqrt{x - 1} + x^2 + x + 1)$. Tìm GTNN của hàm số $f(x)$.*

**Lời giải.** ĐK: $x \ge 1$. Đặt $u = e^x + 2^x > 0 \Rightarrow u' > 0$; $v = \sqrt{x - 1} + x^2 + x + 1 > 0 \Rightarrow v' > 0\ (\forall x > 1)$. Suy ra $f'(x) = u'v + uv' > 0,\ \forall x > 1$. Vậy $\min\limits_{x \ge 1} f(x) = f(1) = 3(e + 2)$ khi $x = 1$.

**Thí dụ 4.** *Tìm các giá trị $m \in \mathbb{Z}$ để phương trình $\sqrt{x - 3} + \sqrt[3]{x + 4} = m(\sqrt{5 - x} + \sqrt{4 - x})$ có nghiệm.*

**Lời giải.** ĐK: $3 \le x \le 4$. Xét $f(x) = \dfrac{\sqrt{x - 3} + \sqrt[3]{x + 4} }{\sqrt{5 - x} + \sqrt{4 - x} } = \dfrac{u}{v}$. Do $u > 0, u' > 0$ và $v > 0, v' < 0$ trên $(3; 4)$ nên $f'(x) = \dfrac{u'v - uv'}{v^2} > 0$, hàm $f(x)$ đồng biến trên $[3; 4]$. Phương trình có nghiệm $\Leftrightarrow f(3) \le m \le f(4) \Leftrightarrow \dfrac{\sqrt[3]{7} }{1 + \sqrt{2} } \le m \le 3$. Vậy $m \in \{1; 2; 3\}$.

**Thí dụ 5.** *Cho hàm số $y = f(x)$ luôn liên tục và có đạo hàm $f'(x) = (x - 1)(x^2 - 4)^2,\ \forall x \in \mathbb{R}$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $g(x) = f\left(\dfrac{e^x + 2^x}{\sqrt{1 - x} + \sqrt{2 - x} } - m\right)$ có $1$ điểm cực trị?*

**Lời giải.** $f'(x) = 0$ có nghiệm đơn duy nhất $x = 1$. Đặt $h(x) = \dfrac{e^x + 2^x}{\sqrt{1 - x} + \sqrt{2 - x} }$ trên $(-\infty; 1)$. Tương tự Thí dụ 4, $h'(x) > 0$ trên $(-\infty; 1)$, khi $x \to -\infty$ thì $h(x) \to 0$ và tại $x = 1$ thì $h(1) = e + 2$. Hàm số $g(x)$ có $1$ điểm cực trị khi $0 < m + 1 < e + 2 \Leftrightarrow -1 < m < e + 1$ (lưu ý bản in xét $m$ nguyên dương và ghi $m = 1$, thực tế $e + 1 \approx 3{,}718$ nên $m \in \{1, 2, 3\}$).

## 3. Bài tập tương tự
1. Cho hàm số $f(x) = x^4 - 2x^2 + 3$. Tìm GTLN và GTNN của hàm số $g(x) = f(x^3 - 3x)$ trên $[0; 2]$.
2. Cho hàm số $y = f(x)$ liên tục và có đạo hàm $f'(x) = (x - 7)(x^2 - 9),\ \forall x \in \mathbb{R}$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để phương trình $f(\sin^3 x + 3\sin x) = m$ luôn có nghiệm?
3. Cho hàm số $f(x) = x^3 - 3x + m$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $g(x) = f(\sin x + 1)$ luôn đồng biến?
4. Cho hàm số $y = f(x)$ liên tục và có đạo hàm $f'(x) = (x^2 - 1)(x - 2)^2,\ \forall x \in \mathbb{R}$. Hàm số $g(x) = f(x^2 + x - 1)$ có bao nhiêu điểm cực trị?
5. Cho hàm số $f(x) = x^3 + 3x^2 + 3mx + 1$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $g(x) = f(x^2 - 2x)$ luôn nghịch biến trên $[0; 2]$?
6. Cho hàm số $y = f(x)$ liên tục và có đạo hàm $f'(x) = (x - 7)(x^2 - 9),\ \forall x \in \mathbb{R}$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $g(x) = f(\cos x - m)$ luôn đồng biến?
