---
layout: thtt_article
title: "Sai lầm ở đâu? Tìm số điểm cực trị của hàm số!"
issue: 488
section: "Sai lầm ở đâu?"
author: "Kihivi – Thân Văn Dự"
pages: "47"
permalink: /thtt/488/14-sai-lam-o-dau-tim-so-diem-cuc-tri-cua-ham-so/
lang: vi
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/photos/header-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Tìm cực trị của hàm đa thức!

*(Đề đăng trên TH&TT số 484, tháng 10 năm 2017)*

**Phân tích.** Cả hai bạn đều giải sai:

- **Đối với bạn Minh:** Đầu tiên, bạn đã tính đạo hàm bị sai. Đạo hàm của hàm $f$ là
  $$f'(x) = -4x^3 + 2(m^2 - 4)x + m + 2$$
  chứ không phải là $f'(x) = -4x^3 + 2(m^2 - 4)x^2 + m + 2$ như bạn đã làm. Từ đó dẫn tới tính toán $f''(x)$ bị sai.

  Phương pháp giải của Minh bị sai ở chỗ là thừa nhận mệnh đề: *Hàm số đạt cực đại tại $x_0 = 0 \Leftrightarrow \begin{cases} f'(0) = 0 \\ f''(0) < 0 \end{cases}$*. Từ đó Minh đã áp dụng hệ thức này để tìm $m$, dẫn tới kết quả sai.

- **Đối với bạn Hoàng:** Tương tự như bạn Minh, bạn Hoàng cũng tính đạo hàm bị sai. Tuy nhiên, phương pháp giải của bạn Hoàng thì đúng vì đã tìm nghiệm của phương trình đạo hàm cấp $1$ tại $x = 0$, sau đó lập bảng biến thiên theo $m$ đó để xem $m$ có thỏa mãn yêu cầu là hàm số có điểm cực đại tại $x_0 = 0$ hay không.

**Lời giải đúng.** Tập xác định: $D = \mathbb{R}$.
$$f'(x) = -4x^3 + 2(m^2 - 4)x + m + 2.$$
Để hàm số đạt cực đại tại $x = 0$ thì
$$f'(0) = 0 \Leftrightarrow m + 2 = 0 \Leftrightarrow m = -2.$$
Với $m = -2 \Rightarrow f(x) = -x^4 + 11$, ta có $f'(x) = -4x^3$; $f'(x) = 0 \Leftrightarrow x = 0$.

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/figures/hinh-14-01.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x) = -x^4 + 11">
  <figcaption>Bảng biến thiên của hàm số $f(x) = -x^4 + 11$.</figcaption>
</figure>

Từ bảng biến thiên, ta có hàm số đạt cực đại tại $x_0 = 0$. Vậy $m = -2$ là giá trị cần tìm.

*Nhận xét.* Các bạn sau đã phát hiện được sai lầm và đưa ra cách giải đúng: Bùi Thị Thùy Trang (10 Toán 1, THPT chuyên Hưng Yên), Cao Thị Linh (12 Toán 1, THPT chuyên Quốc học Huế).

*Kihivi*

---

## Đề kỳ này: Tìm số điểm cực trị của hàm số!

Trong giờ ôn tập môn toán của lớp 12A3, thầy giáo yêu cầu học sinh trả lời câu hỏi sau:

**Câu hỏi.** Số điểm cực trị của hàm số $y = x - 3\sqrt[3]{x^2}$ là:
- **A.** $0$
- **B.** $1$
- **C.** $2$
- **D.** $3$

Sau một lúc suy nghĩ, bạn Tùng đã xung phong lên bảng. Lời giải của bạn Tùng như sau:

- Tập xác định: $\mathbb{R}$;
- $y' = 1 - \dfrac{2}{\sqrt[3]{x}}$;
- $y' = 0 \Leftrightarrow 1 - \dfrac{2}{\sqrt[3]{x}} = 0 \Leftrightarrow \sqrt[3]{x} = 2 \Leftrightarrow x = 8$.

Suy ra hàm số có một điểm cực trị. Vậy ta chọn đáp án **B**.

*Theo bạn câu trả lời của bạn Tùng đúng hay sai? Nếu sai, lời giải của bạn như thế nào!*

*Thân Văn Dự (GV THPT Lạng Giang số 1, Bắc Giang)*
