---
layout: thtt_article
title: "Sai lầm ở đâu? Một cách tính tổng & Giải đáp: Bài toán thật đơn giản!"
slug: "12-sai-lam-o-dau-mot-cach-tinh-tong-va-giai-dap"
section: "Sai lầm ở đâu?"
author: "Trần Văn Thương, Ngọc Hiển"
issue: 415
month: "01"
year: 2012
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/415/12-sai-lam-o-dau-mot-cach-tinh-tong-va-giai-dap/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/photos/header-sailam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Một cách tính tổng

Một học sinh nêu lời giải cho bài toán tính toán hình học như ở dưới đây.

**Bài toán.** *Cho tam giác đều $ABC$ nội tiếp trong đường tròn tâm $O$ bán kính $R$. $M$ là một điểm tùy ý trên đường tròn. Tính tổng $MA^4 + MB^4 + MC^4$ theo $R$.*

*Lời giải.* Ta có hằng đẳng thức $(a - b)^4 = a^4 + b^4 + 6a^2 b^2 - 4ab(a^2 + b^2)$.

Áp dụng vào bài toán trên ta có:

$$\begin{aligned}
MA^4 &= \left(\overrightarrow{OA} - \overrightarrow{OM}\right)^4 \\
&= \overrightarrow{OA}^4 + \overrightarrow{OM}^4 + 6\overrightarrow{OA}^2 \cdot \overrightarrow{OM}^2 - 4\overrightarrow{OA} \cdot \overrightarrow{OM}\left(\overrightarrow{OA}^2 + \overrightarrow{OM}^2\right) \\
&= 8R^4 - 8R^2 \cdot \overrightarrow{OM} \cdot \overrightarrow{OA} \quad (\text{vì } OA = OB = OC = OM = R).
\end{aligned}$$

Tương tự $MB^4 = 8R^4 - 8R^2 \cdot \overrightarrow{OM} \cdot \overrightarrow{OB}$; $MC^4 = 8R^4 - 8R^2 \cdot \overrightarrow{OM} \cdot \overrightarrow{OC}$.

Từ đó:

$$MA^4 + MB^4 + MC^4 = 24R^4 - 8R^2 \overrightarrow{OM}\left(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}\right) = 24R^4$$

(do tam giác $ABC$ đều nên $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \vec{0}$).

Vậy $MA^4 + MB^4 + MC^4 = 24R^4$.

Bạn hãy kiểm tra xem lời giải của bạn đó đã đúng chưa nhé! Cách tính của bạn như thế nào?

*Trần Văn Thương (GV THPT Phú Mỹ, Tân Thành, Bà Rịa – Vũng Tàu)*

---

## Giải đáp: Bài toán thật đơn giản!

*(Đề đăng trên THTT số 412, tháng 10 năm 2011)*

Rõ ràng lời giải của bạn Nam là sai. Vì trong không gian với hệ trục tọa độ Descartes thì phương trình $x^2 + y^2 = 1$ là phương trình của một *mặt trụ tròn xoay* chứ không phải là phương trình của một đường tròn.

Ta có thể giải lại bài toán như sau:

Ta thấy họ mặt cầu $(S_\alpha)$ tồn tại, vì $a^2 + b^2 - c = \sin^2\alpha + \cos^2\alpha + 8 = 9 > 0$.

Gọi $I(x_I; y_I; z_I)$ là tâm của một mặt cầu thuộc họ $(S_\alpha)$. Ta có $I(\sin\alpha; \cos\alpha; 0)$.

Từ đó suy ra $x_I^2 + y_I^2 = \sin^2\alpha + \cos^2\alpha = 1$. Dẫn đến $I$ luôn nằm trên đường tròn có PT:

$$\begin{cases} x^2 + y^2 = 1 \\ z = 0. \end{cases}$$

(Đường tròn này là giao của mặt trụ tròn xoay có PT $x^2 + y^2 = 1$ và mặt phẳng $xOy$) (đpcm).

*Nhận xét.* Các bạn sau có đáp án đúng: Đinh Ngọc Hân (12A1, THPT Hồ Xuân Hương, Hà Nội); Hoàng Đình Quang (12A1, THPT Quỳnh Côi, Thái Bình); Đinh Việt Thắng (12 Lí, THPT chuyên Lê Hồng Phong, Nam Định); Đường Ngọc Lan (12H, THPT chuyên Vị Thanh, Hậu Giang). — *Ngọc Hiển*
