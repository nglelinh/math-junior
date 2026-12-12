---
layout: thtt_article
title: "Về cách giải một bài toán viết phương trình đường thẳng trong không gian"
slug: "03-ve-cach-giai-mot-bai-toan-viet-phuong-trinh-duong-thang-trong-khong-gian"
section: "Diễn đàn dạy và học toán"
author: "Nguyễn Đức Hồng (GV trường THPT Yên Mỹ, Hưng Yên)"
issue: 289
month: "07"
year: 2001
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/289/03-ve-cach-giai-mot-bai-toan-viet-phuong-trinh-duong-thang-trong-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn Dạy và Học toán">
</figure>

Trong sách giáo khoa Hình học lớp 12 xuất bản năm 2000 có bài tập 10 mục 9, chương II:

**Bài tập:** Viết phương trình của đường thẳng qua điểm $M(0, 1, 1)$ vuông góc với đường thẳng $d_1$ và cắt đường thẳng $d_2$ được cho bởi các phương trình sau:

$$(d_1): \frac{x-1}{3} = \frac{y+2}{1} = \frac{z}{1}; \qquad (d_2): \begin{cases} x + y - z + 2 = 0 \\ x + 1 = 0 \end{cases}$$

Sách bài tập đã hướng dẫn giải như sau:

Gọi $d$ là đường thẳng cần tìm thì $d = (\alpha) \cap (\beta)$, trong đó $(\alpha)$ là mặt phẳng đi qua $M$ và vuông góc với $d_1$, còn $(\beta)$ là mặt phẳng đi qua $M$ và chứa đường thẳng $d_2$.

Lời giải trên là đầy đủ nếu trong đề bài có ngụ ý tồn tại duy nhất đường thẳng $d$, tuy nhiên trong trường hợp tổng quát chưa chứng tỏ chắc chắn rằng $d$ tồn tại và $d$ cắt $d_2$: có thể $d \parallel d_2$ trong mặt phẳng $(\beta)$ hoặc $(\alpha) \parallel (\beta)$ hoặc $(\alpha)$ trùng với $(\beta)$.

Nếu xét thêm vị trí tương đối của $d$ và $d_2$ thì lời giải trở nên "cồng kềnh" và đôi khi cách làm trên tỏ ra không hiệu lực trong trường hợp bài toán có vô số nghiệm (khi $d_2 \subset (\alpha)$ tức là $(\alpha)$ trùng với $(\beta)$) hoặc bài toán vô nghiệm (khi $d_2 \parallel (\alpha)$ tức là $(\alpha) \parallel (\beta)$).

Tôi xin đưa ra cách giải quyết bài toán trên trong trường hợp tổng quát như sau:

### Phương pháp 1

Mặt phẳng $(\alpha)$ đi qua điểm $M(0, 1, 1)$ và vuông góc với $d_1$ sẽ nhận véctơ chỉ phương của $d_1$ là $\vec{u} = (3, 1, 1)$ làm véctơ pháp tuyến nên phương trình $(\alpha)$ có dạng:

$$3(x - 0) + 1(y - 1) + 1(z - 1) = 0 \Leftrightarrow 3x + y + z - 2 = 0.$$

Gọi $d$ là đường thẳng cần tìm. Gọi $N = d_2 \cap (\alpha)$ thì tọa độ của $N$ là nghiệm của hệ

$$\begin{cases} 3x + y + z - 2 = 0 \\ x + y - z + 2 = 0 \\ x + 1 = 0 \end{cases} \qquad (1)$$

Giải hệ $(1)$ có nghiệm là $x = -1, y = 2, z = 3$.

Đường thẳng $d$ cần tìm đi qua $M, N$ và nhận $\overrightarrow{MN} = (-1, 1, 2)$ làm véctơ chỉ phương nên $d$ có phương trình là:

$$\frac{x}{-1} = \frac{y-1}{1} = \frac{z-1}{2}.$$

### Phương pháp 2

Gọi $d$ là đường thẳng cần tìm. Giả sử $P(x_0, y_0, z_0)$ là giao điểm của $d$ và $d_2$ thì ta có $P \in d_2$ nên

$$\begin{cases} x_0 + y_0 - z_0 + 2 = 0 \\ x_0 + 1 = 0 \end{cases} \qquad (2)$$

Vì $M \notin d_2$ nên $M \ne P \Rightarrow \overrightarrow{MP} = (x_0, y_0 - 1, z_0 - 1)$ là một véctơ chỉ phương của $d$. Véctơ chỉ phương của $d_1$ là $\vec{u} = (3, 1, 1)$. Mà $d \perp d_1$ nên $\vec{u} \perp \overrightarrow{MP}$ hay $\vec{u} \cdot \overrightarrow{MP} = 0$

$$\Leftrightarrow 3x_0 + 1(y_0 - 1) + 1(z_0 - 1) = 0 \Leftrightarrow 3x_0 + y_0 + z_0 - 2 = 0 \qquad (3)$$

Từ $(2)$ và $(3)$ ta có:

$$\begin{cases} 3x_0 + y_0 + z_0 - 2 = 0 \\ x_0 + y_0 - z_0 + 2 = 0 \\ x_0 + 1 = 0 \end{cases} \qquad (4)$$

Giải $(4)$ có nghiệm là $x_0 = -1, y_0 = 2, z_0 = 3$ nên tìm được $P(-1, 2, 3) \Rightarrow \overrightarrow{MP} = (-1, 1, 2)$.

Vậy phương trình $d$ là:

$$\frac{x}{-1} = \frac{y-1}{1} = \frac{z-1}{2}.$$

Trong cả 2 phương pháp trên hệ phương trình $(1)$ hoặc $(4)$ có thể vô nghiệm, có 1 nghiệm, có vô số nghiệm suy ra bài toán có thể vô nghiệm, có 1 nghiệm, có vô số nghiệm.

Chẳng hạn với các bài toán sau cách giải theo hướng dẫn của sách bài tập là không hiệu quả:

- **Bài 1.** Viết phương trình của đường thẳng đi qua $M(1, 3, 0)$ vuông góc với đường thẳng $d_1$ và cắt đường thẳng $d_2$ được xác định bởi các phương trình sau:

$$(d_1): \frac{x-2}{1} = \frac{y+1}{2} = \frac{z-1}{-2}, \qquad (d_2): \begin{cases} x = 1 + 2t \\ y = 2 - 2t \\ z = -1 - t \end{cases}$$

*Kết quả:* có vô số đường thẳng $d \subset (\alpha)$ thỏa mãn yêu cầu bài toán, các đường thẳng này có phương trình dạng

$$\begin{cases} x = 1 + at \\ y = 3 + bt \\ z = ct \end{cases} \quad \text{với } a + 2b - 2c = 0 \text{ và } a : b : c \ne (-2) : 2 : 1.$$

- **Bài 2.** Viết phương trình của đường thẳng đi qua điểm $M(2, 1, 1)$, vuông góc với đường thẳng $d_1$ và cắt đường thẳng $d_2$ được xác định bởi các phương trình sau:

$$(d_1): \frac{x+1}{3} = \frac{y-2}{2} = \frac{z}{1}, \qquad (d_2): \begin{cases} x = 2 - 3t \\ y = 3 + 2t \\ z = 2 + 5t \end{cases}$$

*Kết quả:* không tồn tại đường thẳng theo yêu cầu bài toán (bài toán vô nghiệm).
