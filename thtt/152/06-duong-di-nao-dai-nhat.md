---
layout: thtt_article
title: "Đường đi nào dài nhất?"
slug: "06-duong-di-nao-dai-nhat"
section: "Toán học và đời sống"
author: "Trần Vũ Thiệu"
issue: 152
month: "11–12"
year: 1986
magazine_pages: "12–13"
lang: vi
permalink: /thtt/152/06-duong-di-nao-dai-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
  <figcaption>Tiêu đề chuyên mục Toán học và đời sống (THTT Số 152, tr. 12)</figcaption>
</figure>

Trong các số báo trước (xem THTT số 13 tháng 10 năm 1965 và số 141 tháng 1-1985), các bạn đã làm quen với bài toán tìm đường đi ngắn nhất giữa hai điểm cho trước trên một mạng lưới đường giao thông đã cho. Tuy nhiên, trong thực tế không phải lúc nào cũng chỉ yêu cầu tìm đường đi ngắn nhất (nhanh nhất), mà có khi lại cần tìm đường đi dài nhất, xa nhất đấy các bạn ạ! Chẳng hạn, khi cần phải hoàn thành một dự án nào đó (ví dụ, xây dựng một ngôi nhà cao tầng), bao gồm nhiều công việc được làm kế tiếp nhau theo một trình tự nhất định (công việc này chỉ có thể bắt đầu khi một số công việc khác đã hoàn thành) thì thời hạn sớm nhất có thể để hoàn thành toàn bộ dự án chính là độ dài của đường đi dài nhất gồm dãy các công việc kế tiếp nhau, bắt đầu từ lúc khởi công đến khi hoàn thành dự án. Bài toán cho những tình huống tương tự được đặt ra như sau: Cho trước một mạng lưới đường đi (mạng có hướng), trên mỗi cạnh của mạng chỉ rõ chiều đi (chiều mũi tên) và thời gian cần thiết để đi trên đoạn đường đó (xem hình vẽ). Chẳng hạn, thời gian đi từ $A$ tới $B$ tốn $5$ giờ, từ $A$ tới $C$ tốn $6$ giờ v.v... Đỉnh $A$ gọi là nguồn và đỉnh $Z$ gọi là đích. Hãy tìm một đường đi dài nhất từ nguồn $A$ tới đích $Z$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/152/figures/fig-06-mang-luoi.svg' | relative_url }}" alt="Mạng có hướng từ nguồn A đến đích Z với các thế vị và đường đi dài nhất A-C-D-E-G-F-Z độ dài 36 giờ">
  <figcaption>Mạng có hướng từ $A$ đến $Z$ với các thế vị trong ngoặc và đường đi dài nhất (nét đậm) tổng độ dài $36$ giờ</figcaption>
</figure>

Có bạn nghĩ rằng vấn đề này cũng chẳng có gì khó, chỉ việc tìm ra tất cả các đường đi có thể từ $A$ tới $Z$, rồi so sánh thời gian đi trên các đường ấy với nhau là có ngay đường đi dài nhất. Tất nhiên, với mạng đơn giản thì cách làm này có thể thực hiện được (Bạn hãy thử làm với mạng vẽ ở trên xem sao: có cả thảy $13$ cách đi khác nhau từ $A$ tới $Z$). Nhưng với những mạng phức tạp thì cách đó không còn thích hợp nữa, vì nó mất rất nhiều thời gian và không có gì bảo đảm tránh khỏi nhầm lẫn, sai sót.

Phương pháp sau đây sẽ giúp giải quyết vấn đề đặt ra một cách khá đơn giản và có thể áp dụng cho cả những mạng lưới phức tạp có hàng nghìn đường đi khác nhau mà vẫn cho kết quả khá nhanh chóng. Ta hãy gán cho mỗi đỉnh (ngã ba, ngã tư, v.v...) của mạng một số gọi là «thế vị» như sau: ta có thế vị của $A$ (đỉnh nguồn) bằng $0$; sau đó gán cho mỗi đỉnh kề $A$ (tức là đỉnh có mũi tên đi từ $A$ tới, cụ thể ở đây là $B$ và $C$) một thế vị bằng thời gian đi trên đoạn đường từ $A$ tới đỉnh ấy: thế vị của $B$ bằng $5$, của $C$ bằng $6$; rồi cho mỗi đỉnh kề $B$ (mà chưa có thế vị) một thế vị bằng thế vị của $B$ cộng với thời gian đi trên đoạn đường từ $B$ tới đỉnh ấy: thế vị của $D$ là $5 + 4 = 9$, v.v... và cứ theo cách đó tiếp tục. Nói chung, một đỉnh chưa có thế vị mà kề một đỉnh đã có thế vị rồi thì được gán cho một thế vị bằng thế vị của đỉnh này cộng thêm thời gian đi trên đoạn đường từ đỉnh này tới đỉnh phải gán thế vị. Làm như vậy cho tới khi mọi đỉnh đều có thế vị.

Sau đó điều chỉnh các thế vị theo quy tắc: nếu hiệu số thế vị của đỉnh ở cuối mũi tên và thế vị của đỉnh ở gốc mũi tên (ví dụ $D$ và $C$) nhỏ hơn thời gian đi trên đoạn đường nối hai đỉnh ấy ($9 - 6 < 8$) thì ta tăng thế vị của đỉnh ở cuối mũi tên (đỉnh $D$) để cho hiệu số nói trên vừa đúng bằng thời gian này (ở đây ta tăng $9$ thành $14$ để có $14 - 6 = 8$). Chừng nào còn điều chỉnh được thì cứ điều chỉnh, cho tới khi nào không điều chỉnh được nữa thì thế vị của mỗi đỉnh (số ghi trong ngoặc cạnh mỗi đỉnh) chính là thời gian dài nhất để đi từ $A$ tới đỉnh ấy; nói riêng thế vị của đỉnh $Z$ sẽ là thời gian dài nhất để đi từ $A$ tới $Z$. Lúc đó trên mạng sẽ có một đường đi từ $A$ tới $Z$ mà thời gian đi trên mỗi đoạn của nó đều bằng hiệu số các thế vị ở hai đầu (đường nét đậm trên hình vẽ): đó chính là đường đi dài nhất từ $A$ tới $Z$ với tổng độ dài bằng $36$ giờ.

Có lẽ bạn sẽ thắc mắc: tại sao có thể khẳng định đó là đường đi dài nhất? Câu giải đáp rất đơn giản. Để tiện việc lý luận ta hãy gọi các đỉnh của mạng lưới là $a_1, a_2, \dots, a_n$ (với $a_1 = A$, $a_n = Z$) và thế vị (sau khi đã điều chỉnh xong) của đỉnh $a_i$ là $v_i$; nếu có đường (mũi tên) đi từ đỉnh $a_i$ tới đỉnh $a_j$ thì ta gọi $t_{ij}$ là thời gian đi trên đoạn đường ấy. Giả sử đường nét đậm (từ $a_1$ tới $a_n$) qua các nút $a_1 = a_{i_1}, a_{i_2}, \dots, a_{i_p} = a_n$; đường này có tính chất như sau:

$$\begin{cases}
v_{i_2} - v_{i_1} = t_{i_1, i_2} \\
v_{i_3} - v_{i_2} = t_{i_2, i_3} \\
\dots \\
v_{i_p} - v_{i_{p-1}} = t_{i_{p-1}, i_p}.
\end{cases}$$

Từ đó, ta tính được thời gian đi trên đường nét đậm này là:

$$t_{i_1, i_2} + t_{i_2, i_3} + \dots + t_{i_{p-1}, i_p} = v_{i_p} - v_{i_1} = v_n - v_1 = v_n - 0 = v_n \tag{1}$$

(bằng thế vị của đỉnh $a_n = Z$).

Mặt khác, nếu có một đường đi bất kỳ từ $a_1$ tới $a_n$ qua các đỉnh $a_1 = a_{j_1}, a_{j_2}, \dots, a_{j_q} = a_n$ thì theo cách xác định các thế vị $v_j$ ta có:

$$\begin{cases}
v_{j_2} - v_{j_1} \ge t_{j_1, j_2} \\
v_{j_3} - v_{j_2} \ge t_{j_2, j_3} \\
\dots \\
v_{j_q} - v_{j_{q-1}} \ge t_{j_{q-1}, j_q}.
\end{cases}$$

Từ đó, ta tính được thời gian đi trên đường đi bất kỳ này là:

$$t_{j_1, j_2} + t_{j_2, j_3} + \dots + t_{j_{q-1}, j_q} \le v_{j_q} - v_{j_1} = v_n - v_1 = v_n - 0 = v_n \tag{2}$$

(bằng thế vị của đỉnh $a_n = Z$).

So sánh $(1)$ và $(2)$ có thể kết luận rằng đường nét đậm (có tính chất đã nêu) chính là đường đi dài nhất từ $A$ tới $Z$.
