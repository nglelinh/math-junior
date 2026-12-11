---
layout: thtt_article
title: "Về một bài toán thi học sinh giỏi Quốc gia THPT năm học 2004–2005"
slug: "08-ve-mot-bai-toan-thi-hsg-quoc-gia-thpt-2004-2005"
section: "Trao đổi – Nghiên cứu"
author: "Hoàng Ngọc Cảnh"
issue: 341
month: "11"
year: 2005
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/341/08-ve-mot-bai-toan-thi-hsg-quoc-gia-thpt-2004-2005/
---

*Hoàng Ngọc Cảnh (GV THPT Chuyên Hà Tĩnh)*

*LTS: Trên Tạp chí THTT số 340, tháng 10.2005 đã giới thiệu đề và lời giải một bài toán rời rạc (Bài 3 trong kì thi HSG Quốc gia THPT môn Toán, Bảng A, 2004–2005). Ở bài báo dưới đây nêu thêm một cách giải khác cho bài toán này của Thầy giáo Hoàng Ngọc Cảnh. Từ cách giải này, tác giả đã chỉ ra có phương án tô màu thỏa mãn điều kiện bài toán ứng với $n \in \{14, 28, 42, 56, 70\}$ và đề xuất thêm một số bài toán tương tự cho các đa giác lồi khác (không phải là bát giác lồi). Xin giới thiệu cùng bạn đọc.*

Trong kì thi Học sinh giỏi Quốc gia THPT năm học 2004–2005 có bài toán số 3 Vòng I làm cho nhiều người suy nghĩ. Đây là một bài toán rời rạc, không phải khó song hầu hết học sinh đều bó tay! Trước hết xin nhắc lại đề ra bài toán.

**Bài 3.** *Trong mặt phẳng cho bát giác lồi $A_1 A_2 A_3 A_4 A_5 A_6 A_7 A_8$ mà không có $3$ đường chéo nào đồng quy. Ta gọi mỗi giao điểm của hai đường chéo là một nút. Xét các tứ giác lồi mà mỗi tứ giác đều có cả bốn đỉnh là đỉnh của bát giác đã cho. Ta gọi mỗi tứ giác như vậy là một tứ giác con. Hãy tìm số nguyên dương $n$ nhỏ nhất có tính chất: Có thể tô màu $n$ nút sao cho với mọi $i, j \in \{1, 2, 3, 4, 5, 6, 7, 8\}; i \ne j$, nếu kí hiệu $S(i; j)$ là số tứ giác con nhận $A_i, A_j$ làm đỉnh và đồng thời có giao điểm hai đường chéo là một nút đã được tô màu thì tất cả các giá trị $S(i; j)$ đều bằng nhau.*

**Lời giải.** Giả sử có một phương án tô màu thỏa mãn các điều kiện bài toán. Đặt $S(i; j) = k$, $k$ nguyên dương. Rõ ràng một điểm được tô màu chung cho $6$ cặp điểm $(A_i; A_j)$, $i \ne j$, mà $A_i, A_j$ là đỉnh của tứ giác có giao điểm của các đường chéo được tô màu đó. Do có tất cả là $C_8^2 = 28$ cặp $(A_i; A_j)$, $i \ne j$, suy ra số các điểm được tô màu là:
$$n = \frac{28k}{6} = \frac{14k}{3}.$$
Do $n$ nguyên dương ($n \le C_8^4 = 70$) suy ra $k$ chia hết cho $3$, dẫn đến $n \ge 14$.

Ta chỉ ra một phương án tô màu thỏa mãn với $n = 14$ tương ứng với $k = 3$. Trên hình 1 các điểm tô màu được đánh dấu ($\bullet$). Vậy $n$ nhỏ nhất là $14$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/bat-giac-hinh-1-n14.svg' | relative_url }}" alt="Hình 1 — Phương án tô màu n = 14 nút (k = 3) trong bát giác lồi">
  <figcaption>Hình 1 — Phương án tô màu $n = 14$ nút ($k = 3$)</figcaption>
</figure>

Sau khi giải xong bài toán ta hãy tiếp tục suy nghĩ: *Với những giá trị nào của $n$ ta có thể tô màu $n$ điểm trong $70$ điểm giao các đường chéo của các tứ giác lồi con có được, thỏa mãn điều kiện của bài toán?* Từ công thức:
$$n = \frac{14k}{3}$$
suy ra $n$ là bội của $14$, $k$ chỉ có thể nhận các giá trị trong tập $S = \{3; 6; 9; 12; 15\}$. Hơn nữa do quan hệ tương đối của "sự tô màu" và "sự không tô màu", giả sử có một phương án tô màu thỏa mãn điều kiện bài toán cho $n$ điểm thì cũng sẽ có một phương án tô màu $(70 - n)$ điểm còn lại bằng đổi lại cách gọi điểm "tô màu" và điểm "không tô màu" cho nhau.

Như vậy ứng với phương án tô màu $n = 14$ ($k = 3$) là phương án tô màu $n = 56$ ($k = 12$).

Với $n = 28$ ($k = 6$) ta chỉ ra cách tô màu như sau (các điểm được tô màu ứng với dấu ($\bullet$), hình 2):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/bat-giac-hinh-2-n28.svg' | relative_url }}" alt="Hình 2 — Phương án tô màu n = 28 nút (k = 6) trong bát giác lồi">
  <figcaption>Hình 2 — Phương án tô màu $n = 28$ nút ($k = 6$)</figcaption>
</figure>

Như vậy, với $n = 70 - 28 = 42$ ($k = 9$) sẽ có phương án tô màu tương ứng thỏa mãn. Cuối cùng hiển nhiên $n = 70$ ($k = 15$) có phương án tô màu tất cả $70$ điểm thỏa mãn điều kiện đề ra. Do đó với mọi $n \in \mathbb{N}^*, n \le 70$, $n$ là bội của $14$ đều có phương án tô màu thỏa mãn đề bài.

Tiếp tục suy nghĩ tôi đã xét bài toán tương tự cho một số đa giác lồi khác (không phải là bát giác). Do khuôn khổ của bài viết, tôi xin tạm dừng tại đây. Rất mong sự góp ý chân tình của bạn đọc.
