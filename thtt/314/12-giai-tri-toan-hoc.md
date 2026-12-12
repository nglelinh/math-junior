---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Điền số vào bảng» — Thăm khu di tích"
slug: "12-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Hồng Quang, Minh Trân"
issue: 314
month: "08"
year: 2003
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/314/12-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/photos/banner-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

## Giải đáp bài: ĐIỀN SỐ VÀO BẢNG

Chúng ta giải bài toán tổng quát đối với bảng kích thước $n \times n$ ô vuông.

- **Với $n$ lẻ:** Theo đầu bài, các số $x_k, y_k$ đều bằng $1$ hay $(-1)$. Giả sử rằng $\displaystyle\sum_{k=1}^{n} x_k + \sum_{k=1}^{n} y_k = 0$, thì trong tất cả các số $x_k, y_k$ số các số lấy giá trị $1$ bằng số các số lấy giá trị $(-1)$. Mặt khác ta có $x_1 x_2 \cdots x_n \cdot y_1 y_2 \cdots y_n$ bằng bình phương của tích tất cả các số của bảng nên bằng $1$. Vậy trong tất cả các số $x_k$ và $y_k$ nói trên, số các số lấy giá trị $(-1)$ phải chẵn. Do đó các số $x_k$ và $y_k$ là tổng của hai số chẵn bằng nhau nên chia hết cho $4$. Nhưng vì bảng có $n$ cột, $n$ hàng nên số các số đó bằng $2n$, mà $n$ lẻ nên không chia hết cho $4$. Mâu thuẫn đó chứng tỏ rằng $\displaystyle\sum_{k=1}^{n} x_k + \sum_{k=1}^{n} y_k \ne 0$ khi $n$ lẻ.

- **Với $n$ chẵn:** Ta có thể chỉ ra một bảng sao cho tổng của $2n$ số hạng là bằng $0$, trong đó các số hạng là tích tất cả các số trên mỗi hàng và trên mỗi cột. Chẳng hạn đó là bảng sau: Hàng thứ nhất gồm toàn số $1$; hàng thứ hai gồm $n - 1$ số $1$ bên trái và một số bên phải là $(-1)$; tổng quát hàng thứ $k$ gồm $n - k + 1$ số $1$ bên trái và $k - 1$ số bên phải là $(-1)$ với $k = 1, 2, \dots, n$. Tích của các số trên hàng thứ $k$ là $(-1)^{k-1}$, do đó tổng của $n = 2m$ số hạng là bằng $0$ trong đó các số hạng là tích các số trên mỗi hàng. Vì bảng đối xứng đối với đường chéo chính, nên ta được kết quả tương tự đối với cột.

Từ lời giải của bài toán tổng quát trên, ta thấy đối với bảng $9 \times 9$ thì không thể điền số thỏa mãn đầu bài. Còn đối với bảng $4 \times 4$, một cách điền số là:

| 1 | 1 | 1 | 1 |
|---|---|---|---|
| 1 | 1 | 1 | $-1$ |
| 1 | 1 | $-1$ | $-1$ |
| 1 | $-1$ | $-1$ | $-1$ |

*Nhận xét:* Các bạn sau có lời giải tốt: Nguyễn Lệnh Quân (Hà Nội), Nguyễn Đức Đôn (Hải Dương), Trần Anh Minh (Nghệ An), Hoàng Tiến Trung (Quảng Trị), Lê Nữ Huyền Trang (Khánh Hòa).

*HỒNG QUANG*

## THĂM KHU DI TÍCH

Một lớp học sinh giỏi toán muốn đi tham quan một khu di tích hình vuông như hình vẽ. Cô giáo phát cho lớp $8$ lá phiếu có đánh số từ $1$ đến $8$ và ra câu đố như sau:

*Nếu đặt được các lá phiếu vào các đỉnh của hình vuông và của hình tam giác ở sa bàn khu di tích sao cho tổng các số trên các lá phiếu ở đỉnh mỗi tam giác có chứa cạnh hình vuông đều bằng nhau và tổng các số trên các lá phiếu ở 4 đỉnh của hình vuông là nhỏ nhất. Bạn nào trong lớp giải được thì cả lớp sẽ được tham quan khu di tích.*

Nếu bạn là lớp trưởng thì bạn xếp các số như thế nào để cả lớp được đi tham quan?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/giai-tri-tham-khu-di-tich.svg' | relative_url }}" alt="Sa bàn khu di tích hình vuông với 8 đỉnh">
  <figcaption>Sa bàn khu di tích</figcaption>
</figure>

*MINH TRÂN (Hương Thủy – Thừa Thiên Huế)*
