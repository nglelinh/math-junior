---
layout: thtt_article
title: "Dùng máy tính để chứng minh các định lí hình học"
slug: "12-dung-may-tinh-de-chung-minh-cac-dinh-li-hinh-hoc"
section: "Tin học & Toán học"
author: "Đỗ Đức Bình (GV. THPT Lam Sơn – Thanh Hóa)"
issue: 288
month: "06"
year: 2001
magazine_pages: "22–24"
pages: "22–24"
lang: vi
permalink: /thtt/288/12-dung-may-tinh-de-chung-minh-cac-dinh-li-hinh-hoc/
---

Chúng ta đã từng nghe nói: máy tính biết đánh cờ, biết soạn nhạc, v.v... Bài báo này sẽ giới thiệu với các bạn về máy tính biết chứng minh các định lí hình học.

Chúng ta hãy xét một định lí hình học cụ thể, chẳng hạn, định lí về đường thẳng Ơle: *"Trong một tam giác thì trực tâm, trọng tâm, tâm đường tròn ngoại tiếp là $3$ điểm thẳng hàng"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p22-duong-thang-ole.svg' | relative_url }}" alt="Tam giác OAB với trực tâm H, trọng tâm G và tâm đường tròn ngoại tiếp C">
</figure>

Để có thể chứng minh được định lí này bằng máy tính, trước hết ta cần biểu diễn giả thiết và kết luận của định lí thành các phương trình đa thức nhiều ẩn. Ta phải dùng các ẩn số để biểu diễn tọa độ một số điểm cho trước vì hình vẽ của ta biến thiên trên mặt phẳng.

Giả sử $\triangle OAB$ có $H$ là trực tâm, $G$ là trọng tâm và $C$ là tâm đường tròn ngoại tiếp. Lấy hệ trục tọa độ $Oxy$ có gốc tại $O$ và tia $OA$ chính là trục hoành. Để việc tính toán cho gọn, ta có thể đặt tọa độ các đỉnh của $\triangle OAB$ như sau: $O = (0, 0)$; $A = (6p, 0)$; $B = (3r, 3s)$.

Khi đó dễ dàng thấy rằng tọa độ các điểm còn lại có thể đặt là:
$$C = (3p, q);\qquad G = (2p + r, s) \quad \text{và} \quad H = (3r, u).$$
Ở đây các biến $p, r, s$ có thể lấy tùy ý mà ta gọi là các *biến độc lập*, còn các biến $q, u$ không thể tùy ý được mà nó phụ thuộc vào các biến $p, r, s$ ta gọi nó là các *biến phụ thuộc*.

Bây giờ ta sẽ biểu diễn giả thiết và kết luận của định lí thành các phương trình đa thức như sau:
- Với cách đặt tọa độ của $C$, ta có ngay $CO = CA$, vì vậy để $C$ là tâm đường tròn ngoại tiếp $\triangle OAB$ cần và đủ là $CO = CB$, điều này tương đương với phương trình:
$$(3p - 3r)^2 + (q - 3s)^2 - 9p^2 - q^2 = 0 \quad \text{hay} \quad h_1 = 0. \qquad (1)$$
- Với cách đặt tọa độ của $H$, ta lại có ngay $BH \perp OA$, do đó để $H$ là trực tâm $\triangle OAB$ ta chỉ cần điều kiện $OH \perp AB$ nữa là đủ. Sử dụng tích vô hướng ta thấy ngay rằng điều này tương đương với phương trình:
$$3r(2p - r) - us = 0 \quad \text{hay} \quad h_2 = 0. \qquad (2)$$

Vậy giả thiết của định lí chỉ gói gọn trong $2$ hệ phương trình $(1), (2)$. Cuối cùng ta biểu diễn kết luận của định lí: $H, G, C$ thẳng hàng khi và chỉ khi các véctơ $\overrightarrow{GC} = (p - r, q - s)$ và $\overrightarrow{GH} = (2r - 2p, u - s)$ là véctơ cộng tuyến. Điều này tương đương với phương trình:
$$(p - r)(u - s) - (2r - 2p)(q - s) = 0 \quad \text{hay} \quad g = 0. \qquad (3)$$

Chú ý các phương trình $h_1 = 0, h_2 = 0, g = 0$ là những phương trình đa thức nhiều ẩn ($5$ ẩn), nghiệm của mỗi phương trình là các bộ gồm $5$ số, trong đó các ẩn $p, r, s$ lấy giá trị tùy ý.

Định lí hình học của ta là đúng nếu từ hệ $\begin{cases} h_1 = 0 \\ h_2 = 0 \end{cases}$ ta suy ra được $g = 0$.

Điều này dẫn tới nhận xét sau: Nếu tồn tại các đa thức $f_1, f_2$ và số nguyên dương $t$ sao cho:
$$g^t = f_1 h_1 + f_2 h_2 \qquad (4)$$
thì định lí sẽ đúng. Thật vậy, rõ ràng từ $h_1 = 0, h_2 = 0$ thì từ $(4)$ ta suy ra $g^t = 0$ và do đó $g = 0$.

Biểu thức $(4)$ nói rằng đa thức $g^t$ được biểu thị bằng tổ hợp tuyến tính của các đa thức $h_1, h_2$. Với hệ thức $(4)$, ta lại có thể viết:
$$1 = g^t \cdot z^t + (1 - g^t z^t) = z^t(f_1 h_1 + f_2 h_2) + (1 - gz)(1 + gz + \dots + g^{t-1} z^{t-1}),$$
hay $1 = z^t f_1 h_1 + z^t f_2 h_2 + (1 - gz)(1 + gz + \dots + g^{t-1} z^{t-1})$.

Điều này lại chứng tỏ $1$ được biểu thị bằng tổ hợp tuyến tính của các đa thức $h_1, h_2, 1 - gz$. Trong lí thuyết chia đa thức, điều này có nghĩa là phần dư khi đem chia $1$ cho hệ đa thức $\{h_1, h_2, 1 - gz\}$ là bằng $0$. Để tìm phần dư này trên máy tính, ta phải có một phần mềm chuyên dụng, chẳng hạn phần mềm đại số **CoCoA** (do một nhóm các nhà toán học ở trường ĐHTH Giênoa – Italia xây dựng để giải các bài toán về đa thức, cung cấp miễn phí tại địa chỉ `cocoa@dima.unige.it`). Với phần mềm này, ta yêu cầu máy thực hiện lệnh sau:

```
NF(1, Ideal(h1, h2, 1 - g*z));
```

Máy cho ta kết quả là `1`, điều này trái với mong muốn của ta là kết quả phải là `0`. Tại sao vậy? Hãy kiểm tra lại từ đầu, định lí của ta không phải là hoàn toàn đúng với mọi giá trị của các biến độc lập $p, r, s$. Chẳng hạn khi $r = s = 0$ thì đỉnh $B$ trùng với đỉnh $O$, lúc này trọng tâm, trực tâm nằm trên đoạn $OA$ còn tâm đường tròn ngoại tiếp có thể ở bất cứ đâu trên đường trung trực của $OA$, nghĩa là $3$ điểm này không thẳng hàng. Những trường hợp mà định lí không còn đúng ta gọi là những *trường hợp suy biến* của định lí. Để tìm các giá trị của các biến độc lập $p, r, s$ làm định lí suy biến, trong Hình học đại số người ta đã chứng minh được rằng giá trị của các biến số $p, r, s$ đó là nghiệm của các đa thức thuộc tập hợp $I$ là giao các tập hợp sau đây:
$$I = (h_1, h_2, 1 - gz) \cap \mathbb{R}[p, r, s].$$
Ở đây $(h_1, h_2, 1 - gz)$ là gồm tất cả các tổ hợp tuyến tính của $3$ đa thức $h_1, h_2, 1 - gz$ còn $\mathbb{R}[p, r, s]$ là vành đa thức $3$ biến số $p, r, s$.

Để tìm tập hợp $I$, với phần mềm CoCoA ta chỉ cần yêu cầu máy thực hiện lệnh sau đây:

```
Elim(z..q, Ideal(h1, h2, 1 - g*z));
```

Máy cho ta kết quả `I = Ideal(s, 3*p*r - (3/2)*r^2)`. Như vậy định lí của ta chỉ sai khi:
$$\begin{cases} s = 0 \\ 3pr - \dfrac{3}{2}r^2 = 0 \end{cases} \iff \left[\begin{aligned} &\begin{cases} s = 0 \\ r = 0 \end{cases} && (*) \\[4pt] &\begin{cases} s = 0 \\ r = 2p \end{cases} && (**) \end{aligned}\right.$$

Ta hãy xem ý nghĩa của các điều kiện $(*)$ và $(**)$ là gì?
- Điều kiện $(*)$: $\begin{cases} s = 0 \\ r = 0 \end{cases}$ khi đó $B \equiv O$.
- Điều kiện $(**)$: $\begin{cases} s = 0 \\ r = 2p \end{cases}$ khi đó $B \equiv A$.

Tức là định lí về đường thẳng Ơle cho $\triangle OAB$ chỉ sai trong $2$ trường hợp: khi $B \equiv O$ hay $B \equiv A$.

Như vậy bằng máy tính chúng ta hoàn toàn có thể kiểm tra được sự đúng đắn của một định lí hình học, máy tính đã giúp chúng ta chỉ rõ một định lí hình học đúng khi nào và sai trong những trường hợp nào.

Bài báo này chủ yếu có tính chất giới thiệu, bạn đọc nào muốn hiểu sâu sắc hơn hãy trang bị cho mình những kiến thức cơ bản về môn Hình học đại số và Đại số máy tính. Những chuyên gia hàng đầu về các lĩnh vực này ở Việt Nam là các nhà toán học đang làm việc tại Phòng Đại số và Lí thuyết số thuộc Viện Toán học Việt Nam.
