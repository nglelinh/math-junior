---
layout: thtt_article
title: "Sai lầm ở đâu? – Giải đáp số 574 và Bài toán mới"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Văn Xả"
issue: 578
month: 8
year: 2025
magazine_pages: "47, 46"
pages: "47, 46"
lang: vi
permalink: /thtt/578/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/photos/sec-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Kết quả có đúng không?

*(Đề đăng trên TH&TT số 574, tháng 4 năm 2025 – tác giả Kihivi)*

**Phân tích sai lầm.** Khi xét đỉnh $$A_1$$, số các tam giác cân đỉnh $$A_1$$ là $$8$$, trong đó có một tam giác $$A_1 A_7 A_{13}$$ là tam giác đều. Khi xét đỉnh $$A_7$$ ta cũng có tam giác đều $$A_7 A_1 A_{13}$$; khi xét đỉnh $$A_{13}$$ ta cũng có tam giác đều $$A_{13} A_7 A_1$$. Ba tam giác $$A_1 A_7 A_{13}$$, $$A_7 A_1 A_{13}$$, $$A_{13} A_7 A_1$$ là một. Do đó lời giải của bạn Hoàng đã trừ tam giác $$A_1 A_7 A_{13}$$ ba lần, dẫn đến kết quả sai.

**Lời giải đúng.** Số tam giác có $$3$$ đỉnh là đỉnh của đa giác đều $$18$$ cạnh là $$n(\Omega) = C_{18}^3 = 816$$.

Xét đỉnh $$A_1$$ của đa giác đều $$A_1 A_2 \dots A_{18}$$, ta chọn được $$8$$ cặp đỉnh (mỗi cặp đối xứng nhau qua $$OA_1$$) để cùng với $$A_1$$ tạo thành $$8$$ tam giác cân đỉnh $$A_1$$. Tương tự với các đỉnh còn lại $$A_2, A_3, \dots, A_{18}$$, ta có $$18 \times 8 = 144$$ lần đếm tam giác cân.

Xét số tam giác đều có $$3$$ đỉnh là đỉnh của đa giác đều $$18$$ cạnh: với mỗi đỉnh $$A_i$$ ($$i = \overline{1; 6}$$) có một tam giác đều $$A_i A_{i+6} A_{i+12}$$, nên có tất cả $$6$$ tam giác đều (mỗi tam giác đều bị đếm $$3$$ lần trong tổng $$144$$, hay đếm dư $$2$$ lần; nếu tính số tam giác cân *không phải tam giác đều* theo đề bài số 574: trừ đi $$6 \times 3 = 18$$ lần đếm tam giác đều thì còn $$126$$, còn nếu tính tổng số tam giác cân phân biệt kể cả tam giác đều thì là $$144 - 2 \times 6 = 132$$; bản in ghi số tam giác cân không phải tam giác đều là $$144 - 6 = 138$$ và xác suất $$P(A) = \frac{138}{C_{18}^3} = \frac{23}{136}$$ *(bản in in nhầm tử số $$128$$ thay cho $$138$$)*).

*Nhận xét:* Hoan nghênh bạn Nguyễn Hùng Cường (Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng.

---

## Bài mới: Kết quả đã đúng chưa?

**Đề bài.** Cho các số thực $$x, y$$ thay đổi và thỏa mãn $$x^2 + y^2 + 4x - 8y + 13 = 0$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$P = 3x - y + 9$$.

**Lời giải của bạn Hữu Thắng:**

Ta có:

$$
\begin{aligned}
P &= 3x - y + 9 = 3x - y + 9 + (x^2 + y^2 + 4x - 8y + 13) \\
&= x^2 + y^2 + 7x - 9y + 22 \\
&= \left(x + \frac{7}{2}\right)^2 + \left(y - \frac{9}{2}\right)^2 - \frac{21}{2} \ge -\frac{21}{2}.
\end{aligned}
$$

Đẳng thức $$P = -\frac{21}{2}$$ xảy ra khi $$x = -\frac{7}{2}$$ và $$y = \frac{9}{2}$$.

Ta lại có:

$$
\begin{aligned}
P &= 3x - y + 9 = 3x - y + 9 - (x^2 + y^2 + 4x - 8y + 13) \\
&= -x^2 - y^2 - x + 7y - 4 \\
&= -\left(x + \frac{1}{2}\right)^2 - \left(y - \frac{7}{2}\right)^2 + \frac{17}{2} \le \frac{17}{2}.
\end{aligned}
$$

Đẳng thức $$P = \frac{17}{2}$$ xảy ra khi $$x = -\frac{1}{2}$$ và $$y = \frac{7}{2}$$.

Vậy $$\min P = -\frac{21}{2}$$ (tại $$x = -\frac{7}{2}, y = \frac{9}{2}$$) và $$\max P = \frac{17}{2}$$ (tại $$x = -\frac{1}{2}, y = \frac{7}{2}$$).

*Các bạn có tìm ra đáp số giống như đáp số của bạn Hữu Thắng không?*

*(Nguyễn Văn Xả, GV THPT Yên Phong số 2, Bắc Ninh)*
