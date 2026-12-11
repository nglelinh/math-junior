---
layout: thtt_article
title: "Giải đáp \"Phương trình logarit vô nghiệm?\" & \"Thật tuyệt vời!\""
slug: "14-sai-lam-o-dau-va-that-tuyet-voi"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Đỗ Bá Chủ (GV THPT Đông Hưng Hà, Thái Bình)"
issue: 390
month: "12"
year: 2009
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/390/14-sai-lam-o-dau-va-that-tuyet-voi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Phương trình logarit vô nghiệm?

*(Đề đăng trên THTT số 386, tháng 8 năm 2009)*

- **Chỗ sai lầm** của bạn học sinh nằm ở bước biến đổi sau:

$$\log_2 \frac{x}{2} = -\log_3 \frac{x}{2} \Leftrightarrow \frac{1}{\log_{\frac{x}{2}} 2} = -\frac{1}{\log_{\frac{x}{2}} 3} \Leftrightarrow \log_{\frac{x}{2}} 3 = -\log_{\frac{x}{2}} 2.$$

Phép biến đổi này chỉ đúng khi $\dfrac{x}{2} \ne 1$, tức là $x \ne 2$. Chính vì ngầm hiểu $\dfrac{x}{2} \ne 1$ trong phép biến đổi trên mà bạn học sinh đó vô tình làm mất nghiệm $x = 2$ của bài toán.

- **Một lời giải đúng cho bài toán trên.**

Phương trình đã cho tương đương với:

$$\begin{aligned}
\log_2 x + \log_3 x &= \log_3 2 + \log_2 2 \\
\Leftrightarrow \log_2 x + \log_3 2 \cdot \log_2 x &= \log_3 2 + 1 \\
\Leftrightarrow \log_2 x (1 + \log_3 2) &= 1 + \log_3 2 \\
\Leftrightarrow \log_2 x &= 1 \Leftrightarrow x = 2.
\end{aligned}$$

Vậy PT đã cho có nghiệm duy nhất $x = 2$.

- **Những bạn sau có đáp án tốt hơn cả:**
  - *Hà Nội:* Nguyễn Văn Quý (11A1 Toán, ĐHKHTN, ĐHQG Hà Nội), Nguyễn Việt Dũng (12 Toán, THPT Sơn Tây), Nguyễn Khả Minh (11A2, THPT Trần Đăng Ninh, Ứng Hòa).
  - *Cần Thơ:* Lê Đại Thành (11A1, THPT chuyên Lý Tự Trọng, TP. Cần Thơ).
  - *Bến Tre:* Cao Thành Chương (11 Toán, THPT chuyên Bến Tre).

*Ngọc Hiển*

## Thật tuyệt vời!

**Bắc** và **Trung** đang tranh luận thì **Nam** bước vào.

**Nam:** Các cậu làm gì mà ồn ào vậy?

**Bắc:** Bọn tớ đang loay hoay mà vẫn chưa tìm được lời giải bài toán:

*Tìm các giá trị của $m$ để hệ sau có nghiệm*

$$\begin{cases} 4x^2 - 3xy + 3y^2 \le 6 \\ x^2 + xy - 2y^2 = m \end{cases} \qquad (*)$$

**Nam:** Bài này quen quen, hình như tớ đã gặp thì phải? Các cậu cứ để tớ!

Nói rồi, **Nam** đặt bút và chỉ một lát sau đưa ra lời giải bài toán.

*Điều kiện cần.* Giả sử hệ $(*)$ có nghiệm $(x; y)$, suy ra

$$\begin{cases} 4x^2 - 3xy + 3y^2 \le 6 \\ -3x^2 - 3xy + 6y^2 = -3m \end{cases}$$

$$\Rightarrow (x - 3y)^2 \le 6 - 3m \Rightarrow 6 - 3m \ge 0 \Rightarrow m \le 2.$$

*Điều kiện đủ.* Với $m \le 2$, xét hệ PT

$$\begin{cases} 4x^2 - 3xy + 3y^2 = 6 \\ x^2 + xy - 2y^2 = 2 \end{cases} \qquad (**)$$

Nếu hệ $(**)$ có nghiệm thì hệ $(*)$ có nghiệm.

$$\text{Hệ } (**) \Leftrightarrow \begin{cases} (x - 3y)^2 = 0 \\ x^2 + xy - 2y^2 = 2 \end{cases} \Leftrightarrow \begin{cases} x = 3y \\ 10y^2 = 2 \end{cases}$$

$$\Leftrightarrow (x; y) \in \left\{ \left(\frac{3\sqrt{5}}{5}; \frac{\sqrt{5}}{5}\right); \left(\frac{-3\sqrt{5}}{5}; \frac{-\sqrt{5}}{5}\right) \right\}.$$

Vậy hệ $(**)$ có nghiệm.

Tóm lại các giá trị cần tìm là $m \le 2$.

Xem xong, **Bắc** và **Trung** cùng vỗ tay reo lên: "Hoan hô **Nam**, một lời giải tuyệt vời!".

Còn các bạn, các bạn cũng tán thưởng cho **Nam** chứ?

*Đỗ Bá Chủ (GV THPT Đông Hưng Hà, Thái Bình)*
