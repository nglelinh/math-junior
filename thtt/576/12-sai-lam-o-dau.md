---
layout: thtt_article
title: "Sai lầm ở đâu? – Giải đáp: Kết quả là 18 hay 20? & Xác suất để 2 rôbốt gặp nhau?"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)"
issue: 576
month: 6
year: 2025
magazine_pages: "46–47"
pages: "46–47"
lang: vi
permalink: /thtt/576/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: KẾT QUẢ LÀ 18 HAY 20?

*(Đề đăng trên TH&TT số 572, tháng 2 năm 2025)*

**Phân tích sai lầm.** Lời giải của Hà đã mắc sai lầm khi xét các số cần lập dạng $\overline{2ab}$: ngoài cách chọn $a$ là $1$ hoặc $5$ thì $a$ có thể là $7$ mà số $\overline{27b}$ vẫn nhỏ hơn $278$, chẳng hạn số $275$, $271$.

**Lời giải đúng như sau.** Ngoài cách bổ sung hai số $275$, $271$ nói trên bài toán còn có thể giải như sau tránh được mắc sai lầm:

Số cần lập có dạng $\overline{1ab}$ hoặc $\overline{2ab}$.
- Xét số có dạng $\overline{1ab}$: Lấy $2$ chữ số trong $4$ chữ số của tập $A \setminus \{1\}$ có $A_4^2 = 12$ số. Suy ra trường hợp này các số lập được là $12$.
- Xét số có dạng $\overline{2ab}$: Trước hết ta tìm số các số có $3$ chữ số đôi một khác nhau từ các chữ số của tập $A$ (bắt đầu bằng $2$), có $A_4^2 = 12$ số. Các số dạng $\overline{2ab}$ lớn hơn hoặc bằng $278$ gồm các số $278, 281, 285, 287$ (có $4$ số). Suy ra số các số dạng $\overline{2ab}$ cần tìm là $12 - 4 = 8$ (số).

Do đó số các số cần tìm là $12 + 8 = 20$. Vậy có $20$ số có ba chữ số đôi một khác nhau nhỏ hơn $278$ lập từ các chữ số đã cho.

*Nhận xét.* Hoan nghênh bạn Trương Quốc Minh (10C2-29, THPT Tây Thạnh, Q. Tân Phú, TP. Hồ Chí Minh) đã phát hiện được sai lầm và đưa ra lời giải đúng.

*KIHIVI*

---

## XÁC SUẤT ĐỂ 2 RÔBỐT GẶP NHAU?

**ĐỀ BÀI.** *Có một bảng ô vuông kích thước $8 \times 8$ như hình vẽ. Một con rôbốt xuất phát từ vị trí $A$ đi đến vị trí $B$, chỉ đi lên trên hoặc sang phải theo các cạnh của hình vuông đơn vị. Cùng lúc đó, một con rôbốt xuất phát từ vị trí $B$ đi đến vị trí $A$, chỉ đi xuống dưới hoặc sang trái theo các cạnh của hình vuông đơn vị. Vận tốc của hai con rôbốt bằng nhau. Tính xác suất để hai con rôbốt đó gặp nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art12-fig01.svg' | relative_url }}" alt="Bảng ô vuông 8x8 với hai đỉnh đối diện A và B">
</figure>

**Lời giải của bạn Minh.** Chọn hệ trục tọa độ $Oxy$ sao cho $A(0; 0)$, $B(8; 8)$. Mỗi đỉnh của hình vuông đơn vị đều có tọa độ dạng $(x; y)$ với $x, y \in \{0; 1; 2; 3; 4; 5; 6; 7; 8\}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art12-fig02.svg' | relative_url }}" alt="Hệ trục tọa độ Oxy trên bảng 8x8 và đường chéo x + y = 8">
</figure>

Hai con rôbốt gặp nhau tại điểm $M(i; j)$ khi và chỉ khi

$$\begin{cases}
i, j \in \{0; 1; 2; 3; 4; 5; 6; 7; 8\} \\
i + j = (8 - i) + (8 - j)
\end{cases} \Leftrightarrow \begin{cases}
i, j \in \{0; 1; 2; 3; 4; 5; 6; 7; 8\} \\
i + j = 8.
\end{cases}$$

Chứng tỏ hai con rôbốt chỉ có thể gặp nhau tại một trong các điểm:

$$M(i; 8 - i), \qquad i \in \{0; 1; 2; 3; 4; 5; 6; 7; 8\} \qquad (1).$$

Xét con rôbốt thứ nhất đi từ $A$ đến một trong các điểm kể tên ở $(1)$. Con rôbốt này có số cách di chuyển là:

$$1 + C_8^1 + C_8^2 + \dots + C_8^7 + 1 = 2^8 \text{ (cách)}.$$

Tương tự, số cách con rôbốt thứ hai đi từ $B$ đến một trong các điểm kể tên ở $(1)$ là:

$$1 + C_8^1 + C_8^2 + \dots + C_8^7 + 1 = 2^8 \text{ (cách)}.$$

Do đó: $n(\Omega) = 2^8 \cdot 2^8 = 2^{16}$.

Xét biến cố $X$: *"Hai con rôbốt gặp nhau"*. Con rôbốt thứ nhất có $C_8^i$ cách đi từ $A$ đến điểm $M(i; 8 - i)$, $i \in \{0; 1; 2; 3; 4; 5; 6; 7; 8\}$. Con rôbốt thứ hai có $C_8^i$ cách đi từ $B$ đến điểm $M(i; 8 - i)$, $i \in \{0; 1; 2; 3; 4; 5; 6; 7; 8\}$.

Suy ra: $n(X) = \displaystyle\sum_{i=0}^{8}(C_8^i)^2 = 12870$.

Xác suất cần tính là:

$$P(X) = \frac{n(X)}{n(\Omega)} = \frac{12870}{2^{16}} = \frac{6435}{32768}.$$

*Các bạn có tìm ra đáp số giống đáp số của bạn Minh không?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
