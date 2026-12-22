---
layout: post
title: "Hệ bất phương trình bậc nhất hai ẩn và ứng dụng tối ưu"
chapter: '35'
order: 2
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Biểu diễn miền nghiệm đa giác của hệ bất phương trình bậc nhất hai ẩn và tìm giá trị lớn nhất, nhỏ nhất của F(x, y) = ax + by tại các đỉnh."
---

Một xưởng sản xuất hiếm khi chỉ có một ràng buộc duy nhất: cùng lúc họ phải tính đến giới hạn vốn, giờ công, diện tích kho và sản lượng tối thiểu. Giao của tất cả các nửa mặt phẳng ràng buộc ấy tạo thành một **miền đa giác**. Điều kỳ diệu là để tối đa hóa lợi nhuận $F(x; y) = ax + by$, ta không cần kiểm tra vô số điểm bên trong đa giác mà chỉ cần tính thử đúng tại **các đỉnh của đa giác**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **hệ bất phương trình bậc nhất hai ẩn** và biểu diễn **miền nghiệm** của hệ bằng cách lấy giao các nửa mặt phẳng;
- tìm tọa độ các **đỉnh của miền đa giác nghiệm** bằng cách giải hệ phương trình các đường biên cắt nhau;
- tìm giá trị lớn nhất (GTLN) hoặc nhỏ nhất (GTNN) của biểu thức tuyến tính $F(x; y) = ax + by$ trên miền đa giác để giải bài toán tối ưu thực tế.

</div>

## Bài toán mở đầu

Một cơ sở chế biến thực phẩm sản xuất hai loại nước ép đóng chai: nước cam ($x$ lít) và nước táo ($y$ lít). Mỗi ngày, nguồn nguyên liệu và máy móc cho phép:
- Tổng lượng nước ép tối đa $60\text{ lít}$ ($x + y \le 60$).
- Lượng nước cam không vượt quá $40\text{ lít}$ ($x \le 40$), và lượng sản xuất không âm ($x \ge 0, y \ge 0$).

Nếu mỗi lít nước cam lãi $10\,000$ đồng và mỗi lít nước táo lãi $20\,000$ đồng, tổng tiền lãi là $F(x; y) = 10x + 20y$ (nghìn đồng). Có hàng ngàn phương án $(x; y)$ nằm trong vùng cho phép — chẳng hạn $(20; 30)$, $(40; 20)$, $(0; 60)$...

**Câu hỏi:** Làm thế nào tìm ra chính xác phương án $(x; y)$ đem lại lợi nhuận cao nhất mà không phải thử mò từng điểm trong vô số điểm thuộc miền nghiệm?

## Trực giác và Khám phá

Để hiểu vì sao cực trị luôn nằm ở **đỉnh** đa giác, hãy hình dung hàm mục tiêu $F(x; y) = x + 2y$ như một **độ cao** hoặc một **đường thẳng đồng mức** $x + 2y = F$:

- Khi cố định một mức lợi nhuận $F$, phương trình $x + 2y = F$ là một đường thẳng.
- Khi ta tăng dần giá trị $F$, đường thẳng này **trượt tịnh tiến song song** với chính nó qua miền đa giác nghiệm $OABC$.
- Điểm cuối cùng mà đường thẳng còn chạm vào đa giác trước khi rời hẳn khỏi vùng cho phép chắc chắn không thể nằm lọt thỏm bên trong đa giác (vì nếu ở bên trong, ta vẫn đẩy đường thẳng tiến thêm chút nữa được!), và thông thường nó chính là một **đỉnh nhô ra xa nhất** theo hướng tăng của $F$.

Hãy quan sát đường thẳng đứt nét $x + 2y = F$ trượt tịnh tiến qua miền đa giác $OABC$ trong minh họa tương tác dưới đây: khi $F$ tăng dần, đường đồng mức rời khỏi đa giác tại điểm cuối cùng chính là đỉnh tối ưu $(0; 6)$:

{% include interactive-frame.html path="interactives/chapter35/linear-programming.html" title="Minh hoạ: Tối ưu tuyến tính trên miền đa giác" description="Animation đường mức F = x + 2y trượt tìm giá trị lớn nhất trên miền nghiệm đa giác." height="330px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ bất phương trình bậc nhất hai ẩn).** **Hệ bất phương trình bậc nhất hai ẩn** là một hệ gồm hai hay nhiều bất phương trình bậc nhất hai ẩn $x, y$.
- Cặp số $(x_0; y_0)$ là một **nghiệm** của hệ nếu nó đồng thời là nghiệm của **tất cả** các bất phương trình trong hệ.
- **Miền nghiệm** của hệ là **giao** các miền nghiệm của từng bất phương trình trong hệ.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Nguyên lí cực trị ở đỉnh).** Giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của biểu thức tuyến tính $F(x; y) = ax + by$ trên một miền đa giác lồi (miền đóng, bị chặn và có các cạnh là đoạn thẳng) luôn đạt được tại **ít nhất một trong các đỉnh** của đa giác đó.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình 4 bước giải bài toán tối ưu tuyến tính:**
1. **Lập hệ bất phương trình:** Xác định các ẩn $(x; y)$ cùng điều kiện ràng buộc và viết biểu thức mục tiêu $F(x; y) = ax + by$.
2. **Xác định miền nghiệm:** Vẽ từng đường biên, gạch bỏ phần không thuộc miền nghiệm để thu được miền đa giác lồi còn lại.
3. **Tìm tọa độ các đỉnh:** Giải các hệ phương trình bậc nhất hai ẩn tương ứng với giao điểm của từng cặp đường biên tạo thành đỉnh đa giác.
4. **Tính và kết luận:** Tính giá trị $F(x; y)$ tại tất cả các đỉnh rồi chọn ra GTLN (hoặc GTNN).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Nhầm giao điểm của hai đường thẳng ngoài đa giác thành đỉnh của đa giác:** Hai đường biên có thể cắt nhau tại một điểm **không** thỏa mãn một bất phương trình khác trong hệ. Sau khi giải giao điểm, luôn kiểm tra xem điểm đó có thực sự nằm trên biên của miền đa giác (tức thỏa mãn toàn bộ hệ) hay không!
2. **Bỏ quên điều kiện $x \ge 0, y \ge 0$:** Trong bài toán thực tế (số sản phẩm, thời gian, diện tích), hai trục tọa độ $Ox, Oy$ thường là các đường biên mặc định.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm GTLN trên miền tứ giác).** Tìm giá trị lớn nhất của $F(x; y) = x + 2y$ với $(x; y)$ thỏa mãn hệ:

$$\begin{cases} x \ge 0 \\ y \ge 0 \\ x + y \le 6 \\ x \le 4. \end{cases}$$

**Lời giải.**
- Vẽ $4$ đường biên: $x = 0$ (trục $Oy$), $y = 0$ (trục $Ox$), $x + y = 6$ (qua $(6; 0), (0; 6)$) và $x = 4$.
- Giao của $4$ nửa mặt phẳng là miền tứ giác $OABC$ (kể cả biên) với $4$ đỉnh:
  - $O(0; 0)$ (giao của $x = 0$ và $y = 0$);
  - $A(4; 0)$ (giao của $x = 4$ và $y = 0$);
  - $B(4; 2)$ (giao của $x = 4$ và $x + y = 6$);
  - $C(0; 6)$ (giao của $x = 0$ và $x + y = 6$).
- Tính giá trị $F(x; y) = x + 2y$ tại $4$ đỉnh:
  - $F(0; 0) = 0 + 2(0) = 0$;
  - $F(4; 0) = 4 + 2(0) = 4$;
  - $F(4; 2) = 4 + 2(2) = 8$;
  - $F(0; 6) = 0 + 2(6) = \mathbf{12}$.

Vậy giá trị lớn nhất là $F_{\max} = 12$, đạt được tại đỉnh $C(0; 6)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm cả GTLN và GTNN trên miền tam giác).** Tìm GTLN và GTNN của biểu thức $F(x; y) = 3x - y$ trên miền nghiệm của hệ:

$$\begin{cases} x + y \ge 2 \\ x - y \le 2 \\ y \le 3. \end{cases}$$

**Lời giải.**
Vẽ $3$ đường thẳng $d_1: x + y = 2$, $d_2: x - y = 2$ và $d_3: y = 3$. Miền nghiệm là tam giác $ABC$ với $3$ đỉnh:
- $A = d_1 \cap d_2$: giải $\begin{cases} x + y = 2 \\ x - y = 2 \end{cases} \implies A(2; 0)$.
- $B = d_2 \cap d_3$: giải $\begin{cases} x - y = 2 \\ y = 3 \end{cases} \implies B(5; 3)$.
- $C = d_1 \cap d_3$: giải $\begin{cases} x + y = 2 \\ y = 3 \end{cases} \implies C(-1; 3)$.

*(Kiểm tra $M(1; 2)$: $1+2=3 \ge 2$, $1-2=-1 \le 2$, $2 \le 3$ đều đúng — $M$ nằm trong tam giác $ABC$.)*
Tính $F(x; y) = 3x - y$ tại $3$ đỉnh:
- $F(2; 0) = 3(2) - 0 = 6$;
- $F(5; 3) = 3(5) - 3 = \mathbf{12}$;
- $F(-1; 3) = 3(-1) - 3 = \mathbf{-6}$.

Vậy $F_{\max} = 12$ tại $(5; 3)$ và $F_{\min} = -6$ tại $(-1; 3)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán tối ưu hóa khẩu phần dinh dưỡng).** Một người cần ít nhất $10$ đơn vị vitamin A và $12$ đơn vị vitamin B mỗi ngày từ hai loại thực phẩm I ($x\text{ kg}$) và II ($y\text{ kg}$). Mỗi kg thực phẩm I chứa $2$ đơn vị vitamin A, $1$ đơn vị vitamin B và có giá $30$ nghìn đồng. Mỗi kg thực phẩm II chứa $1$ đơn vị vitamin A, $3$ đơn vị vitamin B và có giá $40$ nghìn đồng. Biết mỗi ngày chỉ ăn tối đa $8\text{ kg}$ thực phẩm I và $6\text{ kg}$ thực phẩm II. Hỏi cần mua bao nhiêu kg mỗi loại để chi phí $F = 30x + 40y$ (nghìn đồng) là nhỏ nhất?

**Lời giải.**
Hệ bất phương trình ràng buộc ($x, y \ge 0$):

$$\begin{cases} 2x + y \ge 10 \\ x + 3y \ge 12 \\ 0 \le x \le 8 \\ 0 \le y \le 6. \end{cases}$$

Các đỉnh của miền nghiệm (gồm các giao điểm thỏa mãn toàn bộ hệ):
- Giao của $2x + y = 10$ và $x + 3y = 12$: nhân đôi phương trình đầu trừ phương trình sau: $5x = 18 \implies x = 3{,}6,\; y = 2{,}8$. Điểm $P(3{,}6; 2{,}8)$ thỏa mãn $0 \le x \le 8$ và $0 \le y \le 6$.
- Giao của $2x + y = 10$ và $y = 6$: $2x = 4 \implies x = 2 \implies Q(2; 6)$ (thỏa $2 + 18 = 20 \ge 12$).
- Giao của $x + 3y = 12$ và $x = 8$: $3y = 4 \implies y = \dfrac{4}{3} \implies R\left(8; \dfrac{4}{3}\right)$ (thỏa $16 + \dfrac{4}{3} \ge 10$).
- Các đỉnh biên ngoài cùng khác: $S(8; 6)$ (cho giá trị $F$ lớn nhất).

Tính $F = 30x + 40y$ tại các đỉnh ứng viên nhỏ nhất:
- $F(3{,}6; 2{,}8) = 30(3{,}6) + 40(2{,}8) = 108 + 112 = \mathbf{220}$ nghìn đồng;
- $F(2; 6) = 30(2) + 40(6) = 60 + 240 = 300$ nghìn đồng;
- $F\left(8; \dfrac{4}{3}\right) = 30(8) + 40 \cdot \dfrac{4}{3} = 240 + 53{,}33 \approx 293{,}33$ nghìn đồng.

Vậy chi phí nhỏ nhất là **$220$ nghìn đồng**, đạt được khi mua $3{,}6\text{ kg}$ thực phẩm I và $2{,}8\text{ kg}$ thực phẩm II.
</div>

## Ứng dụng

- **Quy hoạch tuyến tính (Linear Programming) trong Kinh tế và Logistics:** Bài toán tìm phương án sản xuất tối ưu hay cắt vật liệu ít hao hụt nhất là ứng dụng kinh điển của hệ bất phương trình bậc nhất hai ẩn. Trong thực tế công nghiệp, khi có hàng trăm biến và hàng nghìn ràng buộc, thuật toán **Simplex** (được George Dantzig phát minh năm 1947) hoạt động theo đúng tinh thần: nhảy từ đỉnh này sang đỉnh kề cạnh của khối đa diện lồi sao cho hàm mục tiêu $F$ luôn tốt hơn!
- **Lập lịch và Phân bổ tài nguyên mạng:** Các hãng hàng không, công ty giao hàng và trung tâm dữ liệu dùng hệ bất phương trình tuyến tính để phân bổ băng thông, lịch bay và đội xe nhằm tối thiểu hóa chi phí nhiên liệu mà vẫn đáp ứng mọi giới hạn an toàn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Kiểm tra điểm $M(2; 1)$ có phải là nghiệm của hệ bất phương trình $\begin{cases} 2x - y > 2 \\ x + 3y \le 6 \end{cases}$ hay không.

<details markdown="1">
<summary>Đáp án</summary>

Thay $x = 2, y = 1$:
- $2(2) - 1 = 3 > 2$ (đúng);
- $2 + 3(1) = 5 \le 6$ (đúng).
Vậy $M(2; 1)$ **là nghiệm** của hệ.

</details>

**Bài 2.** Tìm giá trị lớn nhất của $F = 5x + 3y$ trên miền tứ giác có các đỉnh $(0; 0)$, $(4; 0)$, $(3; 4)$ và $(0; 5)$.

<details markdown="1">
<summary>Đáp án</summary>

Tính tại $4$ đỉnh:
- $F(0; 0) = 0$;
- $F(4; 0) = 20$;
- $F(3; 4) = 15 + 12 = \mathbf{27}$;
- $F(0; 5) = 15$.
Vậy $F_{\max} = 27$ tại $(3; 4)$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Xác định tọa độ các đỉnh của miền nghiệm hệ bất phương trình:

$$\begin{cases} x \ge 0 \\ y \ge 0 \\ x + 2y \le 8 \\ 2x + y \le 10. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

- Giao $x = 0, y = 0$: $O(0; 0)$.
- Giao $y = 0, 2x + y = 10$: $A(5; 0)$ (thỏa $5 + 0 \le 8$).
- Giao $x = 0, x + 2y = 8$: $C(0; 4)$ (thỏa $0 + 4 \le 10$).
- Giao $x + 2y = 8$ và $2x + y = 10$: giải hệ được $x = 4, y = 2 \implies B(4; 2)$.
Vậy miền nghiệm là tứ giác $OABC$ với $4$ đỉnh $O(0; 0), A(5; 0), B(4; 2), C(0; 4)$.

</details>

![Minh họa Bậc 1 & Bậc 2: Miền tứ giác lồi và xác định tọa độ 4 đỉnh OABC]({{ site.baseurl }}/public/images/chapter35/ex_35_02_b1_b2_polygons.svg)

**Bài 4.** Tại sao hệ bất phương trình $\begin{cases} x + y \le 2 \\ x + y \ge 5 \end{cases}$ không có nghiệm nào (miền nghiệm là tập rỗng)? Mô tả vị trí hình học của hai nửa mặt phẳng đó.

<details markdown="1">
<summary>Đáp án</summary>

Không có cặp số $(x; y)$ nào mà tổng $x + y$ vừa $\le 2$ lại vừa $\ge 5$. Về mặt hình học, hai đường biên $x + y = 2$ và $x + y = 5$ song song với nhau; miền nghiệm thứ nhất nằm phía dưới đường $x + y = 2$, miền thứ hai nằm phía trên đường $x + y = 5$, nên chúng hoàn toàn tách rời nhau (giao bằng $\varnothing$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một hộ nông dân dự định trồng dứa và củ đậu trên diện tích tối đa $10\text{ ha}$. Nếu trồng dứa cần $20$ công/$\text{ha}$ và lãi $5$ triệu đồng/$\text{ha}$; trồng củ đậu cần $30$ công/$\text{ha}$ và lãi $6$ triệu đồng/$\text{ha}$. Biết tổng số công không quá $240$ công. Hỏi cần trồng bao nhiêu $\text{ha}$ mỗi loại để tổng thu nhập lớn nhất?

<details markdown="1">
<summary>Đáp án</summary>

Gọi $x, y$ là diện tích trồng dứa và củ đậu ($x, y \ge 0$). Ta có hệ:

$$\begin{cases} x + y \le 10 \\ 20x + 30y \le 240 \iff 2x + 3y \le 24 \\ x \ge 0,\; y \ge 0. \end{cases}$$

Các đỉnh của miền tứ giác: $(0; 0)$, $(10; 0)$, $(0; 8)$ và giao của $x + y = 10$ với $2x + 3y = 24$ là $(6; 4)$.
Tính $F = 5x + 6y$:
- $F(0; 0) = 0$;
- $F(10; 0) = 50$;
- $F(0; 8) = 48$;
- $F(6; 4) = 30 + 24 = \mathbf{54}$.
Vậy lãi lớn nhất là **$54$ triệu đồng** khi trồng $6\text{ ha}$ dứa và $4\text{ ha}$ củ đậu.

</details>

![Minh họa Bậc 2 & Bậc 3: Hệ vô nghiệm tách rời và bài toán trồng dứa – củ đậu]({{ site.baseurl }}/public/images/chapter35/ex_35_02_b2_b3_empty_and_farm.svg)

**Bài 6.** Tìm GTNN của $F = x + y$ trên miền nghiệm không bị chặn $\begin{cases} x \ge 0 \\ y \ge 0 \\ 2x + y \ge 4. \end{cases}$ Biểu thức $F$ có GTLN trên miền này không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Miền nghiệm nằm ở góc phần tư thứ nhất phía trên đường thẳng $2x + y = 4$ (có hai đỉnh biên là $(2; 0)$ và $(0; 4)$).
- Tại $(2; 0)$: $F = 2$.
- Tại $(0; 4)$: $F = 4$.
Vì $x, y$ có thể tăng tùy ý về $+\infty$ (miền không bị chặn phía trên), nên $F = x + y$ **không có GTLN**, nhưng có **GTNN bằng $2$** tại $(2; 0)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Cho miền tam giác $ABC$ có các đỉnh $A(0; 0)$, $B(4; 0)$ và $C(2; 4)$. Hãy điền giá trị của hai hàm mục tiêu $F_1 = x + y$ và $F_2 = 2x + y$ tại $3$ đỉnh, rồi giải thích vì sao với $F_2 = 2x + y$, cả hai đỉnh $B(4; 0)$ và $C(2; 4)$ đều đạt cùng GTLN:

| Đỉnh | $F_1(x; y) = x + y$ | $F_2(x; y) = 2x + y$ |
| :--- | :--- | :--- |
| $A(0; 0)$ | $\dots$ | $\dots$ |
| $B(4; 0)$ | $\dots$ | $\dots$ |
| $C(2; 4)$ | $\dots$ | $\dots$ |

<details markdown="1">
<summary>Đáp án</summary>

- Tại $A(0; 0)$: $F_1 = 0$, $F_2 = 0$.
- Tại $B(4; 0)$: $F_1 = 4$, $F_2 = 8$.
- Tại $C(2; 4)$: $F_1 = 6$, $F_2 = 8$.
Với $F_2 = 2x + y$, đường đồng mức $2x + y = 8$ trùng đúng với cạnh $BC$ của tam giác! Do đó không chỉ $B$ và $C$ mà **mọi điểm nằm trên đoạn thẳng $BC$** đều cho cùng giá trị lớn nhất bằng $8$.

</details>

![Minh họa Bậc 3 & Bậc 4: Miền không bị chặn và đường đồng mức 2x + y = 8 trùng cạnh BC]({{ site.baseurl }}/public/images/chapter35/ex_35_02_b3_b4_unbounded_level.svg)

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong Bài tập 3 gốc (sản xuất bàn và ghế), nghiệm tối ưu $(4; 2)$ may mắn là cặp số nguyên. Nhưng nếu hệ phương trình các đường biên cho ra đỉnh tối ưu có tọa độ lẻ, chẳng hạn $(3{,}7; 2{,}4)$, trong khi số bàn $x$ và số ghế $y$ bắt buộc phải là **số nguyên** ($x, y \in \mathbb{N}$), liệu ta có được phép chỉ đơn giản làm tròn thành $(4; 2)$ không? Hãy kiểm tra xem $(4; 2)$ có chắc chắn thỏa mãn hệ ràng buộc ban đầu không, và thử nghĩ xem ta nên tìm điểm nguyên tối ưu như thế nào?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Miền nghiệm của hệ $\begin{cases} x \ge 0 \\ y \ge 0 \\ x + y \le 3 \end{cases}$ là hình gì và có các đỉnh nào?

<details markdown="1">
<summary>Đáp án</summary>

Là miền tam giác vuông có $3$ đỉnh: $(0; 0)$, $(3; 0)$ và $(0; 3)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm GTNN của $F = 2x + 3y$ trên miền tam giác có các đỉnh $(1; 1)$, $(4; 1)$ và $(2; 5)$.

<details markdown="1">
<summary>Đáp án</summary>

Tính tại $3$ đỉnh: $F(1; 1) = 5$; $F(4; 1) = 11$; $F(2; 5) = 19$. Vậy $F_{\min} = 5$ tại $(1; 1)$.

</details>

**Bài tập 3 (Vận dụng).** Một xưởng sản xuất bàn ($x$) và ghế ($y$). Mỗi chiếc bàn lãi $400$ nghìn đồng, mỗi chiếc ghế lãi $300$ nghìn đồng. Giới hạn sản xuất thoả mãn $x \ge 0, y \ge 0$, $2x + y \le 10$ và $x + y \le 6$. Tính số bàn và ghế cần làm để tổng tiền lãi $F = 400x + 300y$ lớn nhất.

<details markdown="1">
<summary>Đáp án</summary>

Các đỉnh của miền tứ giác: $(0; 0)$, $(5; 0)$ (từ $2x = 10$), $(4; 2)$ (giao của $2x+y=10$ và $x+y=6$), và $(0; 6)$.
Tính $F$: $F(0; 0) = 0$; $F(5; 0) = 2\,000$; $F(4; 2) = 1\,600 + 600 = \mathbf{2\,200}$; $F(0; 6) = 1\,800$.
Vậy lãi lớn nhất là $2\,200$ nghìn đồng ($2{,}2$ triệu) khi làm **$4$ bàn và $2$ ghế**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Miền nghiệm của hệ bất phương trình:** là **giao** các nửa mặt phẳng nghiệm của từng bất phương trình trong hệ (thường là một miền đa giác lồi).
- **Nguyên lí cực trị:** GTLN và GTNN của $F(x; y) = ax + by$ trên một miền đa giác lồi luôn đạt được tại **ít nhất một đỉnh** của đa giác.
- **Quy trình:** Vẽ đường biên $\to$ xác định miền đa giác $\to$ giải hệ tìm tọa độ các đỉnh $\to$ thay vào $F$ để chọn GTLN/GTNN.
</div>
