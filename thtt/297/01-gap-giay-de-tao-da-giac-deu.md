---
layout: thtt_article
title: "Gấp giấy để tạo đa giác đều & Giải đáp «Đường đi của quân mã trên bàn cờ»"
slug: "01-gap-giay-de-tao-da-giac-deu"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 297
month: "03"
year: 2002
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/297/01-gap-giay-de-tao-da-giac-deu/
---

## Gấp giấy để tạo đa giác đều

Trong thực tiễn thường gặp trường hợp có một tấm gỗ, tấm tôn, miếng bìa, tờ giấy... hình vuông mà phải xác định một hình đa giác đều bên trong có diện tích khá lớn nhưng không có dụng cụ đo vẽ kĩ thuật.

Để làm điều đó có thể dùng cách gấp giấy. Từ mảnh giấy hình vuông $ABCD$ tạo thành các tam giác đều $APD$, $AEF$, bằng cách gấp giấy như sau (hình 1): Cho $A$ trùng $D$, $B$ trùng $C$ để có $HK$, sau đó cho $AB$ trùng với $AP$ với $P$ nằm trên $HK$ để có $AE$ rồi gấp theo $AC$ để có $AF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-01-gap-giay.svg' | relative_url }}" alt="Hình 1: Gấp giấy hình vuông ABCD để tạo tam giác đều APD và AEF">
  <figcaption>Hình 1</figcaption>
</figure>

### Dành cho bạn đọc

Từ mảnh giấy hình vuông bạn hãy gấp giấy để tạo thành:
- Hình lục giác đều
- Hình ngũ giác đều

sao cho mỗi hình này có $4$ đỉnh đều nằm trên cạnh hình vuông.

Tặng phẩm dành cho lời giải đầy đủ, giải thích rõ ràng.

## Giải đáp bài: Đường đi của quân mã trên bàn cờ

1) Ta chia bàn cờ $4 \times 2001$ ô thành các hình chữ nhật $A_1, A_2, \dots, A_{667}$ kích thước $4 \times 3$ ô. Có nhiều cách đi quân mã từ ô đầu (Đ) đến ô cuối (C) liên tiếp qua tất cả các ô của bàn cờ, dưới đây chỉ ra $2$ cách ở hình 2 và hình 3, trong đó với mỗi đường đi qua các hình chữ nhật ở giữa chỉ ghi hai điểm đầu bởi cùng một số.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-01-quan-ma-h2.svg' | relative_url }}" alt="Hình 2: Cách đi thứ nhất của quân mã trên bàn cờ 4 x 2001">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-01-quan-ma-h3.svg' | relative_url }}" alt="Hình 3: Cách đi thứ hai của quân mã trên bàn cờ 4 x 2001">
  <figcaption>Hình 3</figcaption>
</figure>

2) Kí hiệu các ô ở hàng thứ nhất và thứ tư là ô biên (B), các ô ở hàng thứ hai và thứ ba là ô lõi (L).

Bàn cờ được tô $2$ màu: đen (Đ) và trắng (T) sao cho $2$ ô kề nhau bất kì không cùng màu.

Mỗi bước đi ($\to$) của quân mã tuân theo các quy tắc sau:
a) $\text{Đ} \to \text{T}$ hoặc $\text{T} \to \text{Đ}$ (hình 4);
b) $\text{B} \to \text{L}$ và $\text{L} \to \text{B}$ hoặc $\text{L} \to \text{L}$.
(Chú ý: không có dạng $\text{B} \to \text{B}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-01-quan-ma-h4.svg' | relative_url }}" alt="Hình 4: Quy tắc đổi màu của mỗi bước đi quân mã">
  <figcaption>Hình 4</figcaption>
</figure>

Ta sẽ chứng minh rằng: *nếu quân mã xuất phát từ ô lõi (L) thì không thể đi hết các ô của bàn cờ.*

Giả sử có cách đi quân mã liên tiếp qua tất cả các ô của bàn cờ thì phải có điều kiện $(*)$: số ô $\text{T} =$ số ô $\text{Đ}$ và số $\text{B} =$ số ô $\text{L}$. Nếu xuất phát từ ô $\text{LT}$ thì mọi đường đi của quân mã biểu thị bởi sơ đồ sau:

$$\begin{array}{ccccccc}
\text{LT} & \longrightarrow & \text{BĐ} & \longrightarrow & \text{LT} & \longrightarrow & \text{BĐ} \longrightarrow \dots \longrightarrow \text{LT} \longrightarrow \text{BĐ} \\
\downarrow & & & & \downarrow & & \downarrow \\
\text{LĐ} & \longrightarrow & \text{BT} & \longrightarrow & \text{LĐ} & \longrightarrow & \dots \longrightarrow \text{BT} \longrightarrow \text{LĐ}
\end{array}$$

Nếu trong cách đi có ít nhất $1$ lần chuyển từ hàng trên của sơ đồ xuống hàng dưới thì số ô $\text{L}$ nhiều hơn số ô $\text{B}$, còn nếu chỉ đi theo hàng trên thì không bao giờ đi qua các ô $\text{LĐ}$ và $\text{BT}$; đều trái với điều kiện $(*)$.

*Các bạn sau đã chỉ ra cách đi của quân mã từ ô Đ, được nhận tặng phẩm:*
1) Phạm Ngọc Tú, 12E, trường THPT Dân tộc nội trú, Đăk Tô, Kon Tum.
2) Nguyễn Minh Đức, 11A, trường THPT Thanh Chương I, Nghệ An.
3) Nguyễn Thị Chung, đội 7 xã Thanh Ngọc, Thanh Chương, Nghệ An.

*PHI PHI*
