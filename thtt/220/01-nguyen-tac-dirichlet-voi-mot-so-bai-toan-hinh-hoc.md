---
layout: thtt_article
title: "Nguyên tắc Dirichlet với một số bài toán hình học"
slug: "01-nguyen-tac-dirichlet-voi-mot-so-bai-toan-hinh-hoc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Hà Đức Vượng (Nam Hà)"
issue: 220
month: "10"
year: 1995
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/220/01-nguyen-tac-dirichlet-voi-mot-so-bai-toan-hinh-hoc/
---

Nguyên tắc mang tên nhà toán học người Đức: Dirichlet (1805–1859), được phát biểu như sau:

> Không thể nhốt $7$ con thỏ vào $3$ cái lồng mà mỗi lồng có không quá $2$ con thỏ.

Ở đây ta chỉ thấy có hai đối tượng là "lồng" và "thỏ". Những người làm toán đã khéo léo từ những đối tượng khác nhau dựng thành những "chiếc lồng" và những "chú thỏ" để vận dụng nguyên tắc Dirichlet, tìm ra lời giải của bài toán khá nhanh và khá lí thú. Ở các bài toán số học ta đã gặp khá nhiều bài toán giải bằng cách vận dụng nguyên tắc này. Do đó trong khuôn khổ của bài viết này chúng ta đề cập đến việc vận dụng nguyên tắc Dirichlet để giải các bài toán hình học.

Để dễ hiểu và dễ vận dụng nguyên tắc này, ta phát biểu nó dưới dạng sau đây:

> *$k, m, n$ là các số nguyên dương thỏa mãn $km < n$. Nếu nhốt $n$ thỏ vào $m$ lồng thì tồn tại ít nhất một lồng được nhốt không ít hơn $k + 1$ thỏ.*

### Bài toán 1

Trong hình vuông cạnh $1$, ta lấy $51$ điểm tùy ý. Chứng minh rằng luôn tìm được ít nhất $3$ điểm nằm trong một hình tròn bán kính $R = \dfrac{1}{7}$.

**Giải:** Ta chia hình vuông thành $25$ hình vuông nhỏ có cạnh là $\dfrac{1}{5}$. Ta coi $51$ điểm là $51$ thỏ và $25$ hình vuông cạnh $\dfrac{1}{5}$ là $25$ lồng. Ta có $2 \cdot 25 < 51$. Vậy theo nguyên tắc Dirichlet ít nhất có $3$ điểm thuộc một hình vuông cạnh $\dfrac{1}{5}$. Hình tròn ngoại tiếp hình vuông này có bán kính

$$R = \frac{1}{5\sqrt{2}} = \frac{1}{\sqrt{50}} < \frac{1}{\sqrt{49}} = \frac{1}{7}$$

ta suy ra điều cần chứng minh.

### Bài toán 2

Trong mặt phẳng cho hình vuông. Người ta vẽ $9$ đường thẳng sao cho mỗi đường thẳng chia hình vuông thành $2$ tứ giác có tỉ số diện tích $\dfrac{2}{3}$. Chứng minh rằng tồn tại ít nhất $3$ đường thẳng đồng quy.

**Giải:** Vì đường thẳng $a_i$ ($i = 1, \dots, 9$) chia hình vuông $ABCD$ thành $2$ tứ giác nên $a_i$ không thể đi qua đỉnh hình vuông và khi đó mỗi tứ giác là một hình thang vuông. Gọi $M, N$ thứ tự là trung điểm $AD$ và $BC$ *(hình vẽ)*. $a_i$ cắt $MN$ tại $O_i$. Từ công thức tính diện tích và tính chất của đường trung bình hình thang ta có $\dfrac{O_i M}{O_i N} = \dfrac{2}{3}$. Do tính chất đối xứng của hình vuông nên có $4$ điểm $O_i$ *(như hình vẽ)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-01-dirichlet-hinh-vuong.svg' | relative_url }}" alt="Hình vuông ABCD với trung điểm M, N và đường thẳng a_i đi qua O_i">
  <figcaption>Đường thẳng $a_i$ cắt đường trung bình $MN$ tại $O_i$ chia tỉ số $2 : 3$</figcaption>
</figure>

Ta coi $9$ đường thẳng là $9$ thỏ và $4$ điểm $O_i$ ($i = 1, \dots, 4$) là $4$ lồng. Vì $2 \cdot 4 < 9$, nên theo nguyên tắc Dirichlet tồn tại ít nhất một lồng được nhốt $3$ thỏ. Hay ít nhất $3$ trong các đường thẳng đó đồng quy.

### Bài toán 3

Cho đa giác lồi $n$-cạnh ($n \ge 5$) được đặt trong hệ tọa độ vuông góc. Biết $5$ đỉnh của đa giác có tọa độ là những số nguyên, hãy chứng minh rằng ít nhất có một điểm thuộc miền trong hoặc trên cạnh của đa giác có tọa độ là các số nguyên.

**Giải:** Chia tập hợp $T$ gồm tất cả các điểm có tọa độ là những số nguyên thành $4$ tập sau:

- Tập $T_1$ gồm tất cả các điểm có tọa độ $(x, y)$ mà $x$ chẵn và $y$ chẵn.
- Tập $T_2$ gồm tất cả các điểm có tọa độ $(x, y)$ mà $x$ chẵn và $y$ lẻ.
- Tập $T_3$ gồm tất cả các điểm có tọa độ $(x, y)$ mà $x$ lẻ và $y$ lẻ.
- Tập $T_4$ gồm tất cả các điểm có tọa độ $(x, y)$ mà $x$ lẻ và $y$ chẵn.

Ta coi các tập $T_1, T_2, T_3, T_4$ là các lồng và $5$ đỉnh có tọa độ nguyên của đa giác là những chú thỏ. Do $1 \cdot 4 < 5$ nên theo nguyên tắc Dirichlet phải có ít nhất $1$ lồng được nhốt ít nhất $2$ thỏ. Hay, ít nhất có $2$ đỉnh $A_i(x_i, y_i)$ và $A_j(x_j, y_j)$ mà $x_i, x_j$ có cùng tính chẵn lẻ; $y_i, y_j$ có cùng tính chẵn lẻ. Suy ra trung điểm $M$ của đoạn $A_i A_j$ có tọa độ

$$\left(\frac{x_i + x_j}{2},\; \frac{y_i + y_j}{2}\right)$$

là những số nguyên.

Vì đa giác là lồi nên $M$ hoặc là điểm thuộc miền trong hoặc là điểm nằm trên cạnh của đa giác.

Tuy nhiên khi vận dụng nguyên tắc Dirichlet bạn cũng cần lưu ý: Nguyên tắc này không cho phép ta chỉ ra "lồng nào" nhốt mấy con thỏ.

### Bài tập tự giải

Sau đây là một số bài toán dành cho bạn đọc tự giải:

1. Trên mặt phẳng cho $6$ điểm tùy ý, không có $3$ điểm nào thẳng hàng. Người ta nối $2$ trong các điểm đã cho với nhau bằng một đoạn thẳng có màu đỏ hoặc màu xanh. Chứng minh rằng tồn tại ít nhất một tam giác có $3$ cạnh là $3$ đoạn thẳng cùng màu.
2. Chứng minh rằng một mặt phẳng cắt một khối tứ diện tạo thành $2$ phần, thì mặt phẳng đó cắt nhiều nhất $4$ cạnh tứ diện và ít nhất là cắt $3$ cạnh của tứ diện.
3. Một rừng thông mọc trên lô đất hình vuông cạnh $1\text{ km}$. Biết rằng tất cả rừng có $4500$ cây thông, mỗi cây chu vi $50\text{ cm}$. Chứng minh rằng có thể chọn trong khu rừng đó $60$ mảnh đất hình chữ nhật có kích thước $10\text{ m} \times 20\text{ m}$, mà trong đó không có một cây thông nào mọc.
