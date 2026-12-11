---
layout: thtt_article
title: "Giải đáp bài «Có hợp lí không?» — Đã chuẩn chưa?"
slug: "17-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Đức Tấn"
issue: 343
month: "01"
year: 2006
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/343/17-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/photos/banner-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Có hợp lí không?

*(Đề đăng trên THTT số 338, tháng 8.2005)*

- Từ cách đánh giá các bất đẳng thức

$$S_{AEF} = \frac{1}{2} S_{AEMF} = \frac{1}{4} AM \cdot EF \ge \frac{1}{4} AM^2 \ge \frac{1}{4} AH^2 = \frac{b^2c^2}{4(b^2 + c^2)}$$

ta thấy $S_{AEF} = \dfrac{b^2c^2}{4(b^2 + c^2)}$ khi $AM = EF$ và $AM = AH$, lúc đó $AB = AC$, hay $\triangle ABC$ vuông cân tại $A$, điều này không phù hợp với đề bài. Nghĩa là việc kết luận giá trị nhỏ nhất của $S_{AEF}$ bằng $\dfrac{b^2c^2}{4(b^2 + c^2)}$ là không đúng!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/sai-lam-hinh-1.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải đúng bài Có hợp lí không?">
  <figcaption>Hình vẽ lời giải đúng</figcaption>
</figure>

- Có thể giải lại bài toán như sau: Dựng $AH \perp BC$. Gọi $I, K$ theo thứ tự là trung điểm của $AB$ và $AC$. Từ $\widehat{ABC} = \dfrac{1}{2}\widehat{AEM} = \widehat{AEF}$ và $\widehat{ACB} = \dfrac{1}{2}\widehat{AFM} = \widehat{AFE}$, suy ra $\widehat{AEF} + \widehat{AFE} = 90^\circ$, dẫn đến $\triangle AEF$ vuông tại $A$. Từ đó:

$$S_{AEF} = \frac{1}{2} AE \cdot AF \ge \frac{1}{2} AI \cdot AK = \frac{bc}{8}.$$

Đẳng thức xảy ra khi và chỉ khi $E \equiv I$ và $F \equiv K$, khi đó $M \equiv H$. Vậy giá trị nhỏ nhất của $S_{AEF}$ bằng $\dfrac{bc}{8}$ đạt được khi và chỉ khi $M \equiv H$.

*Nhận xét.* Rất nhiều bạn đọc gửi bài bình luận về tòa soạn; các bạn có đáp án tốt và sớm nhất đến từ Thái Nguyên, Hà Nội, Hải Dương, Thanh Hóa. *(Ngọc Hiển)*

## Đã chuẩn chưa?

Có bài toán: *"Chứng minh rằng với mọi số thực $x, y, z$ lớn hơn $-1$, ta có*

$$\frac{1 + x^2}{1 + y + z^2} + \frac{1 + y^2}{1 + z + x^2} + \frac{1 + z^2}{1 + x + y^2} \ge 2\text{"}$$

với lời giải như sau: Nếu $x < 0$, ta thay $x$ bởi $(-x)$ thì hai biểu thức đầu của vế trái trong bất đẳng thức đã cho không đổi, còn biểu thức thứ ba giảm xuống (do mẫu số tăng lên). Từ đó không mất tính tổng quát có thể giả sử rằng $x \ge y \ge z \ge 0$.

Từ $(x - 1)^2 \ge 0$, suy ra $3(x^2 + 1) \ge 2(x^2 + x + 1)$. Đẳng thức xảy ra khi và chỉ khi $x = 1$.

Do đó

$$\frac{1 + x^2}{1 + y + z^2} \ge \frac{1 + x^2}{1 + x + x^2} \ge \frac{2}{3}.$$

Tương tự ta cũng có

$$\frac{1 + y^2}{1 + z + x^2} \ge \frac{2}{3}; \qquad \frac{1 + z^2}{1 + x + y^2} \ge \frac{2}{3}.$$

Từ đó suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

Theo các bạn lời giải trên đã chuẩn chưa? Lời giải của bạn như thế nào?

*Nguyễn Đức Tấn (TP. Hồ Chí Minh)*
