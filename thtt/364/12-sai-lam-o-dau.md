---
layout: thtt_article
title: "Giải đáp bài «Giá trị nhỏ nhất \"quá nhỏ\"?» & Đề ra có vấn đề?"
slug: "12-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Chí Linh (Krông Năng, Đắk Lắk)"
issue: 364
month: "10"
year: 2007
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/364/12-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/photos/banner-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Giá trị nhỏ nhất "quá nhỏ"?

*(Đề đăng trên THTT số 354, tháng 12.2006 — Ngọc Hiển)*

Nhận thấy rằng khi $a = b = -\dfrac{1}{2}$ thì $A = -\dfrac{5}{2} \ne -\dfrac{25}{4}$, chứng tỏ $-\dfrac{25}{4}$ không phải giá trị nhỏ nhất cần tìm. Sai lầm trong lời giải trước nằm ở chỗ hai bất đẳng thức (1) và (2) không đồng thời xảy ra dấu bằng: nếu $A = -\dfrac{25}{4}$ thì phải có $a = b = -\dfrac{1}{2}$ và $2a^2 + 3b^2 = 5$, hệ này vô nghiệm.

**Giải lại bài toán.** Áp dụng BĐT Bunyakovski cho hai bộ số $(\sqrt{2}; \sqrt{3})$ và $(a\sqrt{2}; b\sqrt{3})$:

$$A^2 = (a\sqrt{2}\cdot\sqrt{2} + b\sqrt{3}\cdot\sqrt{3})^2 \le 5(2a^2 + 3b^2) \le 25 \quad (\text{do } 2a^2 + 3b^2 \le 5).$$

Suy ra $-5 \le A \le 5$. Ta có $A = -5 \Leftrightarrow a = b$, $2a + 3b = -5$ và $2a^2 + 3b^2 = 5 \Leftrightarrow a = b = -1$. Vậy $A_{\min} = -5$ khi và chỉ khi $a = b = -1$.

*Các bạn nhận tặng phẩm:* Trần Bá Bách (Hà Nội), Nguyễn Quang Chấn (Bắc Ninh), Trần Thế Phúc (Hải Dương), Nguyễn Quốc Hội (Nghệ An), Tô Anh Tin (Bình Định).

## Đề ra có vấn đề?

*Tác giả: Nguyễn Chí Linh (Krông Năng, Đắk Lắk)*

Một bạn học sinh giải câu V đề thi tuyển sinh Đại học khối D năm 2004: *Chứng minh phương trình $x^5 - x^2 - 2x - 1 = 0$ (1) có nghiệm duy nhất* như sau:

Viết lại (1) thành $x^5 - (x + 1)^2 = 0$ (2), suy ra $x \ge 0$. PT (2) tương đương với

$$\left(x^{\frac{5}{2}} - x - 1\right)\left(x^{\frac{5}{2}} + x + 1\right) = 0 \qquad (3)$$

Đặt $t = x^{\frac{1}{2}} \ge 0$, lúc đó $t^5 + t^2 + 1 > 0$ (4). PT (3) trở thành $(t^5 - t^2 - 1)(t^5 + t^2 + 1) = 0$. Từ (4) suy ra $t^5 - t^2 - 1 = 0$ có nghiệm $t \ge 0$, dẫn đến PT $x^5 - x^2 - 1 = 0$ có nghiệm $x \ge 0$. Kết hợp với (1) được $-2x = 0 \Rightarrow x = 0$, thử lại $x = 0$ không phải nghiệm. Vậy PT đã cho vô nghiệm?!

*Bạn học sinh băn khoăn chẳng lẽ đề bài có vấn đề? Các bạn hãy giải thích giúp bạn ấy nhé!*
