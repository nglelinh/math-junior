---
layout: thtt_article
title: "Giải đáp: Sử dụng công thức véctơ nhanh gọn! & Bài giải quá gọn!"
slug: "15-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Văn Lạc"
issue: 337
month: "07"
year: 2005
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/337/15-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Sử dụng công thức véctơ nhanh gọn!

*(Đề đăng trên THTT số 332, tháng 2.2005)*

Lời giải kết luận $m = -2$ thì $A, B, C, D$ lập thành một tứ giác là hoàn toàn sai lầm. Việc lập luận $A, B, C, D$ lập thành một tứ giác $\Leftrightarrow \overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD}$ đồng phẳng là không chính xác, đây chỉ là điều kiện cần. Vì nếu $A, B, C$, hoặc $A, C, D$ thẳng hàng thì các véctơ $\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD}$ vẫn đồng phẳng nhưng bốn điểm $A, B, C, D$ không lập thành một tứ giác. Chúng ta cũng có thể thấy ngay rằng với $m = -2$ thì $\overrightarrow{AD} = (-4, 4, 12)$, $\overrightarrow{AC} = (-1, 1, 3)$ dẫn đến $\overrightarrow{AD} = 4\overrightarrow{AC}$, suy ra $A, C, D$ thẳng hàng, lúc đó $A, B, C, D$ không thể lập thành một tứ giác được.

Có thể giải lại bài toán như sau:

Ta có $A, B, C, D$ lập thành tứ giác

$$\Leftrightarrow \begin{cases} \overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD} \text{ đồng phẳng} \\ \text{Trong } 4 \text{ điểm } A, B, C, D \text{ không có } 3 \text{ điểm nào thẳng hàng.} \end{cases}$$

**Kết luận:** Không có giá trị nào của $m$ thỏa mãn điều kiện bài toán.

Những bạn sau có đáp án tốt hơn cả: *Phan Đình Quân* (Hà Nội), *Trần Văn Tỏ* (Vĩnh Phúc), *Vũ Đình Duy* (Thái Nguyên), *Lê Hà Kiệt* (Quảng Ngãi), *Dương Minh Tuấn* (Vĩnh Long).

*Ngọc Hiển*

## Bài giải quá gọn!

Trong giờ luyện tập giải toán hình học phẳng THCS giáo viên nêu bài toán: *Cho đường tròn tâm $O$ cố định, bán kính $R$ không đổi và một điểm $I$ cố định ở bên trong đường tròn đó. Hai dây cung $AB$ và $CD$ của đường tròn vuông góc với nhau tại $I$. Tìm giá trị lớn nhất của diện tích $\triangle IAC$ khi các dây cung $AB$ và $CD$ quay quanh $I$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/sai-lam-day-cung.svg' | relative_url }}" alt="Hình vẽ đường tròn tâm O với hai dây cung vuông góc AB và CD">
  <figcaption>Hình vẽ minh họa bài «Bài giải quá gọn!»</figcaption>
</figure>

Học sinh trong lớp đã đưa ra một vài cách giải cho bài toán trên, trong đó có một cách như sau:

Gọi $IH$ và $IM$ lần lượt là đường cao và trung tuyến của $\triangle AIC$. Ta có $IH \le IM$, mà $IM = \dfrac{1}{2}AC$ nên

$$IH \le \frac{1}{2}AC \le \frac{1}{2}(2R) = R.$$

Do đó $S_{IAC} = \dfrac{1}{2}IH \cdot AC \le \dfrac{1}{2}R \cdot 2R = R^2$.

Vậy giá trị lớn nhất của diện tích $\triangle IAC$ là $R^2$.

Một cách giải thật ngắn gọn! Bạn thấy thế nào?

*Nguyễn Văn Lạc (Phòng Giáo dục Tiên Lãng, Hải Phòng)*
