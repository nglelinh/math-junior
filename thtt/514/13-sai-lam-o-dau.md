---
layout: thtt_article
title: "Sai lầm ở đâu? – Giải đáp số 510 & Điều kiện để có cực tiểu!"
slug: 13-sai-lam-o-dau
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 514
month: "04"
year: 2020
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/514/13-sai-lam-o-dau/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải nào đúng? *(Đề đăng trên TH&TT số 510, tháng 12/2019)*

**Phân tích sai lầm.** Sai lầm của bạn *Thu* là ngộ nhận góc $\widehat{MSN}$ trong tam giác $SMN$ chắc chắn là góc giữa hai đường thẳng $SM$ và $SN$. Thực tế, góc giữa hai đường thẳng $SM, SN$ có thể là $\widehat{MSN}$ (nếu nhọn) hoặc góc bù $180^\circ - \widehat{MSN}$ (nếu tù).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-27-chop-tu-giac-deu.svg' | relative_url }}" alt="Hình chóp tứ giác đều S.ABCD với giao tuyến d song song AB, CD">
<figcaption>Hình chóp tứ giác đều $S.ABCD$.</figcaption>
</figure>

**Lời giải đúng.** Gọi $O = AC \cap BD$; $M, N$ lần lượt là trung điểm của $AB, CD$; và $d = (SAB) \cap (SCD)$. Vì $AB \parallel CD$ nên $d$ đi qua $S$ và $d \parallel AB \parallel CD$.

Do $\triangle SAB$ cân tại $S$ nên $SM \perp AB \Rightarrow SM \perp d$; tương tự $SN \perp d$. Suy ra góc giữa hai mặt phẳng $(SAB)$ và $(SCD)$ là góc giữa hai đường thẳng $SM, SN$, nên $\widehat{MSN} = 60^\circ$ hoặc $\widehat{MSN} = 120^\circ$.

Trong tam giác cân $SMN$ có $O$ là trung điểm $MN$ nên $\widehat{OSM} = \dfrac{1}{2}\widehat{MSN}$. Mặt khác góc giữa $(SAB)$ và $(ABCD)$ là $\widehat{SMO}$ trong tam giác vuông $SMO$ (vuông tại $O$), nên:

$$\widehat{SMO} = 90^\circ - \widehat{OSM} = 90^\circ - \frac{1}{2}\widehat{MSN} \Rightarrow \widehat{SMO} = 60^\circ \text{ hoặc } \widehat{SMO} = 30^\circ.$$

Vì $S.ABCD$ là hình chóp tứ giác đều nên góc giữa $(SAD)$ và $(ABCD)$ cũng bằng $60^\circ$ hoặc $30^\circ$.

*Nhận xét (KIHIVI):* Rất tiếc không có bạn nào phát hiện được sai lầm.

## Điều kiện để có cực tiểu!

Trong giờ dạy toán lớp 12A, thầy giáo đưa ra bài toán: *Tìm $m$ để hàm số $f(x) = (m + 1)x^4 + 3mx^3 - 2m + 2020$ đạt cực tiểu tại $x = 0$.*

Lời giải của bạn *Vân*:
Hàm số có tập xác định $\mathbb{R}$, với $f'(x) = 4(m + 1)x^3 + 9mx^2$ và $f''(x) = 12(m + 1)x^2 + 18mx$.
Hàm số đạt cực tiểu tại $x = 0$ nếu:

$$\begin{cases} f'(0) = 0 \\ f''(0) > 0 \end{cases} \Leftrightarrow \begin{cases} 4(m + 1) \cdot 0 + 9m \cdot 0 = 0 \\ 12(m + 1) \cdot 0 + 18m \cdot 0 > 0. \end{cases}$$

Hệ trên vô nghiệm nên bạn *Vân* kết luận không có giá trị nào của $m$ để hàm số đạt cực tiểu tại $x = 0$.

*Các bạn trong lớp nhìn nhau phân vân. Hãy cho biết ý kiến của bạn về lời giải của bạn Vân. Lời giải của bạn thế nào?*
— *Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
