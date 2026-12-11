---
layout: thtt_article
title: "Cách giải hay, độc đáo"
slug: "03-cach-giai-hay-doc-dao"
section: "Phương pháp giải toán"
author: "Ngô Hân (Hà Nội)"
issue: 219
month: "9"
year: 1995
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/219/03-cach-giai-hay-doc-dao/
---

Sau khi đã biết cách giải một bài toán, các bạn hãy cố gắng tìm thêm những cách giải khác (nếu có) để chọn ra cách giải hay nhất, đôi khi độc đáo.

Xin nêu một số bài toán dưới đây cùng với cách giải hay hoặc độc đáo để chúng ta cùng học tập.

---

### Bài toán 1

*Vừa gà vừa chó 36 con. Trói lại cho tròn đếm đủ 100 chân. Hỏi có mấy gà, mấy chó?*

Đây là một bài toán cổ ở nước ta mà các học sinh phổ thông đều biết cách giải bằng các phương pháp: giả thiết tạm, phương trình, hệ phương trình, v.v...

Sau đây là cách giải rất hay và độc đáo của G. Pôlya, một nhà toán học và tâm lí học nổi tiếng:

Giả sử những con gà và chó giống như những con vật ở rạp xiếc biết thực hiện theo lệnh của người điều khiển là phải đứng ở một tư thế rất đặc biệt: mỗi con gà chỉ được đứng bằng một chân, mỗi con chó chỉ được đứng bằng 2 chân sau (tức là mỗi con phải co một nửa số chân của mình lên khỏi mặt đất).

Như vậy theo đề toán, ta suy ra tổng số chân chạm đất của 36 con vừa gà, vừa chó là 50 chân (vì có tất cả là 100 chân).

Nếu 36 con toàn là gà thì chỉ có 36 chân chạm đất. Do đó số chân thừa ra là:
$$50 - 36 = 14 \text{ (chân)}.$$

Số chân này ứng với số chó vì mỗi con chó so với mỗi con gà được tính thêm một chân chạm đất.

Vậy có 14 chó và còn lại là 22 gà.

Cách giải này thật đơn giản, dễ hiểu và như «xiếc» vậy!

---

### Bài toán 2

*Cho 3 số bất kì $x, y, z$. Chứng minh đẳng thức:*
$$(x + y + z)^3 - x^3 - y^3 - z^3 = 3(x + y)(y + z)(z + x).$$

Cách giải thông thường của bài toán này là thực hiện các phép toán ở vế trái bằng cách dùng các hằng đẳng thức, rồi nhóm các hạng tử để có nhân tử chung và cuối cùng được kết quả là vế phải của đẳng thức cần chứng minh.

Có một cách giải hơi «lạ» đối với các bạn học sinh phổ thông cơ sở là dựa vào mối liên quan giữa nghiệm của một đa thức với phép chia đa thức cho nhị thức:

*Đa thức $P(x)$ có nghiệm $x = a$ khi và chỉ khi đa thức $P(x)$ chia hết cho nhị thức $x - a$.*

Vì vậy, đối với bài toán đã nêu, ta đặt:
$$P = (x + y + z)^3 - x^3 - y^3 - z^3 \tag{1}$$
và nếu coi $P$ là một đa thức với biến số $x$ thì $x = -y$ là một nghiệm, vì khi $x = -y$ ta có:
$$P = (-y + y + z)^3 - (-y)^3 - y^3 - z^3 = 0.$$
Do đó $P$ chia hết cho $(x + y)$.

Mặt khác $P$ là một đa thức đối xứng giữa các biến $x, y, z$ nên $P$ cũng chia hết cho $(y + z)$ và $(z + x)$, tức là $P$ được phân tích thành nhân tử có dạng:
$$P = (x + y)(y + z)(z + x) Q. \tag{2}$$

Vì $P$ viết ở dạng $(1)$ là đẳng cấp bậc 3 và $P$ viết ở dạng $(2)$ muốn là đẳng cấp bậc 3 thì $Q$ phải là một hằng số.

Do đó nếu cho $x = y = z = 1$ thì giá trị của $P$ viết ở dạng $(1)$ sẽ là:
$$P = (1 + 1 + 1)^3 - 1^3 - 1^3 - 1^3 = 24 \tag{3}$$
và giá trị của $P$ viết ở dạng $(2)$ sẽ bằng:
$$P = (1 + 1)(1 + 1)(1 + 1) Q = 8Q. \tag{4}$$

So sánh $(3)$ và $(4)$ suy ra $Q = 3$.

Vậy:
$$P = (x + y + z)^3 - x^3 - y^3 - z^3 = 3(x + y)(y + z)(z + x).$$

---

### Bài toán 3

*Cho các số không âm $a_1, a_2, \dots, a_n$. Chứng minh bất đẳng thức:*
$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n}.$$
*Nó trở thành đẳng thức khi $a_1 = a_2 = \dots = a_n$.*

Ở thế kỉ III trước Công nguyên, Ơclit, nhà toán học cổ ở Ai Cập, bằng phương pháp hình học đã tìm ra bất đẳng thức nêu trên trong trường hợp $n = 2$ và gọi là bất đẳng thức Ơclit.

Năm 1821, Côsi, nhà toán học lỗi lạc Pháp đã chứng minh bất đẳng thức trong trường hợp tổng quát, nên ta gọi bất đẳng thức trong bài toán 3 là bất đẳng thức Côsi.

Nhiều nhà toán học khác đã chứng minh bất đẳng thức Côsi theo các cách khác nhau, tuy rằng cũng dùng phương pháp chứng minh quy nạp và đều phải chứng minh dài. Ngay chứng minh của Côsi cũng khá dài nên không nêu ra ở đây.

Cách đây không lâu, Kong–Ming–Chong ở Malaysia đã đưa ra một cách giải khác, tương đối ngắn gọn như sau:

Trước hết, đặt:
$$T = \frac{a_1 + a_2 + \dots + a_n}{n}.$$
Khi đó bất đẳng thức ở trên tương đương với bất đẳng thức:
$$T^n \ge a_1 a_2 \dots a_n. \tag{1}$$

Nếu $a_1 = a_2 = \dots = a_n$ thì $(1)$ trở thành đẳng thức, vì $T^n = T \cdot T \cdots T = a_1 a_2 \dots a_n$.

Nếu $a_1, a_2, \dots, a_n$ không bằng nhau tất cả thì phải có bất đẳng thức thực sự:
$$T^n > a_1 a_2 \dots a_n. \tag{2}$$

Ta chứng minh $(2)$ bằng quy nạp.

Dễ thấy $(2)$ đúng với $n = 2$, tức là:
$$a_1 \ne a_2 \Rightarrow T^2 = \left(\frac{a_1 + a_2}{2}\right)^2 > a_1 a_2.$$

Giả sử $(2)$ đúng với $n - 1$ số không bằng nhau tất cả có trung bình cộng bằng $T$. Ta phải chứng minh $(2)$ đúng với $n$.

Thật vậy, trong các số $a_1, a_2, \dots, a_n$ không bằng nhau tất cả phải có một số bé hơn $T$ và một số lớn hơn $T$, giả sử là $a_1$ và $a_2$:
$$a_1 < T < a_2.$$
Do đó ta có:
$$(T - a_1)(a_2 - T) > 0$$
hay là:
$$a_1 + a_2 - T > \frac{a_1 a_2}{T} \ge 0.$$

Ta xét $n - 1$ số không âm sau đây:
$$a_3, a_4, \dots, a_n, (a_1 + a_2 - T).$$
*(Lưu ý: tổng của $n - 1$ số này bằng $(n - 1)T$, nên trung bình cộng của chúng đúng bằng $T$.)*

Nếu $n - 1$ số nói trên không bằng nhau tất cả thì theo giả thiết quy nạp ta có:
$$T^{n-1} > a_3 a_4 \dots a_n (a_1 + a_2 - T) > a_3 a_4 \dots a_n \cdot \frac{a_1 a_2}{T}.$$
*(Trường hợp cả $n - 1$ số đều bằng $T$ thì $T^{n-1} = a_3 a_4 \dots a_n (a_1 + a_2 - T) > a_3 a_4 \dots a_n \cdot \dfrac{a_1 a_2}{T}$ cũng đúng.)*

Vậy $T^n > a_1 a_2 \dots a_n$.

---

### Bài toán 4

*Cho 2 đường tròn $(C_1)$ và $(C_2)$ cắt nhau và gọi $A$ là một trong các giao điểm của chúng. Hai chất điểm $M_1$ và $M_2$ chuyển động trên $(C_1)$ và $(C_2)$ tương ứng, xuất phát từ $A$ cùng một lúc, theo cùng một chiều và có vận tốc góc không đổi. Sau một vòng $M_1$ và $M_2$ trở về $A$ cùng một lúc.*

*Chứng minh rằng có một điểm $P$ trong mặt phẳng sao cho ở bất kì thời điểm nào trong quá trình chuyển động thì hai chất điểm $M_1$ và $M_2$ luôn cách đều $P$.*

Bài toán này là bài toán số 3, do Liên Xô (cũ) đề xuất trong kì thi Toán quốc tế lần thứ 21, tổ chức tại Luân Đôn (Anh) năm 1979.

Cách giải do Ban giám khảo nêu ra là dựa vào các phương trình chuyển động theo vận tốc góc và dùng các công thức lượng giác để biến đổi thành hệ phương trình, nhưng giải không đơn giản.

Lê Bá Khánh Trình trong đoàn dự thi Việt Nam đã có cách giải «rất đẹp, rất độc đáo» như lời ca ngợi của ông Chủ tịch Hội đồng giám khảo quốc tế trong kì thi thứ nhất *(đoạt giải đặc biệt tại IMO 1979)*. Cách giải đó như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-02-hai-duong-tron-chuyen-dong.svg' | relative_url }}" alt="Hai đường tròn (C1), (C2) cắt nhau tại A, B và hình thang vuông M1M2B2B1">
  <figcaption>Hình vẽ minh họa lời giải bài toán IMO 1979</figcaption>
</figure>

Vì sau một vòng $M_1$ và $M_2$ trở về $A$ cùng một lúc nên ở một thời điểm bất kì thì độ lớn (số đo góc) của cung mà $M_1$ đã đi qua bằng độ lớn của cung mà $M_2$ đã đi qua *(xem hình vẽ)*.

Do đó nếu gọi $B$ là giao điểm thứ hai của hai đường tròn và ta nối $AB, M_1 B, M_2 B$ thì có:
$$\widehat{M_1 B A} + \widehat{M_2 B A} = 180^\circ,$$
tức là 3 điểm $M_1, M_2$ và $B$ thẳng hàng.

Gọi $B_1$ là điểm đối xứng với $B$ qua tâm $O_1$, $B_2$ là điểm đối xứng với $B$ qua tâm $O_2$.

Ta có hình thang $M_1 M_2 B_2 B_1$ vuông tại $M_1$ và $M_2$. Do đó nếu $P$ là trung điểm của cạnh bên $B_1 B_2$ thì $P$ sẽ cách đều $M_1$ và $M_2$ vì $P$ nằm trên đường trung bình của hình thang vuông (tức là $P$ nằm trên đường trung trực của đoạn thẳng $M_1 M_2$).

Vì $B_1$ và $B_2$ cố định (do $B$ cố định) nên trung điểm $P$ cũng cố định.

Các bạn hãy tìm các cách giải khác đối với 4 bài toán đã nêu xem có cách giải nào hay hơn không và khi gặp các bài toán khác, các bạn cũng nên làm như vậy!
