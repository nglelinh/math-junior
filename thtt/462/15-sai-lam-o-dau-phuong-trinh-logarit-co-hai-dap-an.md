---
layout: thtt_article
title: "Giải đáp «Lời giải đã trọn vẹn?» & «Phương trình Lôgarit có hai đáp án?»"
slug: "15-sai-lam-o-dau-phuong-trinh-logarit-co-hai-dap-an"
section: "Sai lầm ở đâu?"
author: "KIHIVI, Nguyễn Trần Hữu (GV THPT Cù Huy Cận, Vũ Quang, Hà Tĩnh)"
issue: 462
month: "12"
year: 2015
magazine_pages: "39"
pages: "39"
lang: vi
permalink: /thtt/462/15-sai-lam-o-dau-phuong-trinh-logarit-co-hai-dap-an/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải đã trọn vẹn?

*(Đề đăng trên TH&TT số 458, tháng 8 năm 2015 — KIHIVI)*

**Nhận xét.** Việc giải thích: "Với mọi $x \in D$ thì $\sqrt{2x - 1} \ge 0$ nên $(*) \Leftrightarrow \dfrac{x - 9}{x - 2015} \le 0$" là chưa đủ căn cứ. Thật vậy, nếu $\sqrt{2x - 1} = 0$ thì giá trị của $\dfrac{x - 9}{x - 2015}$ tuỳ ý thì $(*)$ vẫn được thỏa mãn. Cũng cần nhắc thêm: phép biến đổi

$$f(x)\cdot g(x) \le 0 \Leftrightarrow \left[\begin{array}{l} \begin{cases} f(x) \ge 0 \\ g(x) \le 0 \end{cases} \\ \begin{cases} f(x) \le 0 \\ g(x) \ge 0 \end{cases} \end{array}\right.$$

thường bị hiểu nhầm là chỉ xét một nhánh khi bỏ qua trường hợp $f(x) = 0$.

**Lời giải đúng.** TXĐ: $D = \left\{x : \dfrac{1}{2} \le x \ne 2015\right\}$.
- Với $\sqrt{2x - 1} = 0 \Leftrightarrow x = \dfrac{1}{2}$ (thỏa mãn).
- Với $x > \dfrac{1}{2}$ thì $(*) \Leftrightarrow \dfrac{x - 9}{x - 2015} \le 0 \Leftrightarrow 9 \le x < 2015$ (thỏa mãn).

Vậy nghiệm của $(*)$ là $\left[\begin{array}{l} x = \dfrac{1}{2} \\ 9 \le x < 2015. \end{array}\right.$

*(Tuyên dương các bạn có phân tích sai lầm xác đáng đến từ Nam Định, Hà Nội, Hưng Yên, Thanh Hóa, Nghệ An, Vĩnh Long.)*

## Phương trình Lôgarit có hai đáp án?

*Nguyễn Trần Hữu (GV THPT Cù Huy Cận, Vũ Quang, Hà Tĩnh)*

Trong giờ bài tập Toán của lớp 12A1, thầy giáo đưa ra bài toán: *Giải phương trình*

$$\frac{3}{2}\log_{\frac{1}{4}}(x + 2)^2 - 3 = \log_{\frac{1}{4}}(4 - x)^3 + \log_{\frac{1}{4}}(x + 6)^3 \qquad (1).$$

Sau một lúc suy nghĩ, bạn **Bình** xung phong lên bảng giải như sau:

ĐK: $\begin{cases} (x + 2)^2 > 0 \\ (4 - x)^3 > 0 \\ (x + 6)^3 > 0 \end{cases} \Leftrightarrow \begin{cases} x \ne -2 \\ -6 < x < 4. \end{cases}$

Với ĐK trên, ta có:

$$\begin{aligned}
(1) &\Leftrightarrow \log_{\frac{1}{4}}\big((x + 2)^2\big)^{\frac{3}{2}} - 3 = \log_{\frac{1}{4}}\big[(4 - x)^3\cdot(x + 6)^3\big] \\
&\Leftrightarrow \log_{\frac{1}{4}}(x + 2)^3 - \log_{\frac{1}{4}}\big[(4 - x)^3\cdot(x + 6)^3\big] = 3 \\
&\Leftrightarrow \frac{x + 2}{(4 - x)(x + 6)} = \frac{1}{4} \Leftrightarrow 4(x + 2) = (4 - x)(x + 6) \\
&\Leftrightarrow x^2 + 6x - 16 = 0 \Leftrightarrow x = 2 \text{ (thỏa mãn)}, \; x = -8 \text{ (loại)}.
\end{aligned}$$

Vậy PT $(1)$ có nghiệm duy nhất $x = 2$.

Sau khi bạn Bình giải xong thì bạn **Phương** đứng dậy xung phong lên bảng làm theo cách khác như sau:

ĐK: $\begin{cases} x \ne -2 \\ -6 < x < 4. \end{cases}$ Với ĐK này, $(1)$ tương đương với:

$$\begin{aligned}
&3\log_{\frac{1}{4}}|x + 2| - 3\log_{\frac{1}{4}}\frac{1}{4} = 3\log_{\frac{1}{4}}(4 - x) + 3\log_{\frac{1}{4}}(x + 6) \\
&\Leftrightarrow \log_{\frac{1}{4}}\big(4|x + 2|\big) = \log_{\frac{1}{4}}\big[(4 - x)(x + 6)\big] \\
&\Leftrightarrow 4|x + 2| = (4 - x)(x + 6) \Leftrightarrow \left[\begin{array}{l} \begin{cases} -2 < x < 4 \\ 4(x + 2) = (4 - x)(x + 6) \end{cases} \\ \begin{cases} -6 < x < -2 \\ -4(x + 2) = (4 - x)(x + 6) \end{cases} \end{array}\right. \\
&\Leftrightarrow \left[\begin{array}{l} \begin{cases} -2 < x < 4 \\ x^2 + 6x - 16 = 0 \end{cases} \\ \begin{cases} -6 < x < -2 \\ x^2 - 2x - 32 = 0 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 2 \\ x = 1 - \sqrt{33}. \end{array}\right.
\end{aligned}$$

Vậy PT $(1)$ có 2 nghiệm là $x = 2$ và $x = 1 - \sqrt{33}$.

*Theo các bạn thì bạn nào giải đúng? Vì sao?*
