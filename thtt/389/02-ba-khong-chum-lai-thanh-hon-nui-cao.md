---
layout: thtt_article
title: "Ba \"KHÔNG\" chụm lại thành hòn núi cao"
slug: "02-ba-khong-chum-lai-thanh-hon-nui-cao"
section: "Nói chuyện với bạn trẻ yêu Toán"
author: "Nguyễn Cảnh Toàn (Hà Nội)"
issue: 389
month: "11"
year: 2009
magazine_pages: "2–4"
pages: "2–4"
lang: vi
permalink: /thtt/389/02-ba-khong-chum-lai-thanh-hon-nui-cao/
---

Học sinh rất sợ điểm "Không". Trong toán học số $0$ lại có công lớn. Sau đây là câu chuyện về ba số $0$ đã dùng cách gây trở ngại nhằm kích thích người làm toán phải sáng tạo để khắc phục sự trở ngại, nhờ vậy mà đẩy toán học lên cao.

### 1) Số mũ "Không"

Theo định nghĩa của lũy thừa thì $a^0$ là vô nghĩa. Nhưng người làm toán không chịu coi nó là vô nghĩa, bởi nếu thế thì sẽ phải chấp nhận nhiều hạn chế khác về sau. Vì $\dfrac{a^m}{a^n} = a^{m-n}$ ($m, n$ là số tự nhiên và $m > n$), còn khi $m = n$ thì vế trái thành $1$ và vế phải thành $a^0$ nên thật là hợp lí nếu quy ước $a^0 = 1$. Từ đây trở đi, coi như đường đã mở thông để lần lượt chấp nhận các số mũ âm, các số mũ hữu tỉ rồi vô tỉ và cuối cùng đi đến hàm số mũ $y = a^x$. Ta hãy tạm dừng để giới thiệu một số $0$ khác.

### 2) Nguyên hàm của $\dfrac{1}{x}$

Nguyên hàm của $x^m$ là $\dfrac{x^{m+1}}{m+1}$, sai khác nhau là một hằng số bất kì. Nhưng vẫn bế tắc nếu $m + 1 = 0$. Số $0$ ở vế phải gây trở ngại nhưng người làm toán đâu có chịu thua. Họ xoay sang tính diện tích của hình giới hạn bởi đường cong $y = \dfrac{1}{x}$, trục hoành và hai đường thẳng vuông góc với trục hoành ở hai điểm có hoành độ là $a$ (hằng số) và $x$ (biến số lớn hơn $a$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-02-hyperbola-area.svg' | relative_url }}" alt="Diện tích hình giới hạn bởi đường cong y = 1/x và các hình chữ nhật">
  <figcaption>Tính diện tích hình phẳng dưới đường cong $y = \dfrac{1}{x}$ trên đoạn $[a; x]$ bằng tổng diện tích các hình chữ nhật.</figcaption>
</figure>

Theo lí thuyết chung thì diện tích đó là một hàm của $x$ có đạo hàm bằng $\dfrac{1}{x}$. Chia đoạn $[a; x]$ ra $n$ phần bằng nhau rồi tính tổng diện tích các hình chữ nhật ở hình vẽ, sau đó cho $n \to +\infty$ thì được diện tích cần tìm. Nó là một hàm logarit với cơ số là giới hạn của $\left(1 + \dfrac{1}{m}\right)^m$ khi $m \to +\infty$. Đó là một số siêu việt xấp xỉ bằng $2{,}71828$ được kí hiệu là $e$.

Như vậy, lần này $m + 1 = 0$, tưởng là đưa tới điều vô nghĩa, lại làm xuất hiện số $e$ với logarit cơ số $e$ của $x$ được kí hiệu là $\ln x$. Xin hãy tạm dừng để giới thiệu nốt số $0$ thứ ba.

### 3) Giải phương trình bậc ba

Phương trình bậc hai $ax^2 + bx + c = 0$ sẽ có $0$ nghiệm nếu $b^2 - 4ac < 0$. Điều này không làm ai thắc mắc vì những phương trình $0$ nghiệm lại ứng với những chuyện vô lí, ví như đòi xây một cái phòng có chu vi $20\text{ m}$ nhưng diện tích là $30\text{ m}^2$. Nhưng hướng sang việc giải các phương trình bậc ba thì lại gặp việc bế tắc khi một phương trình bậc hai tham gia vào cách giải có $0$ nghiệm.

Ta hãy lấy phương trình $x^3 - x = 0$ làm ví dụ. Rõ ràng nó có ba nghiệm là $0, -1, 1$. Nhưng nếu giải phương trình đó bằng cách sau đây thì bế tắc mặc dù cách giải rất hợp lí:

Ta đổi ẩn số $x$ thành tổng của hai ẩn số $y$ và $z$ lệ thuộc vào nhau; lệ thuộc như thế nào, hạ hồi phân giải. Thay $x$ bằng $y + z$, ta có

$$(y + z)^3 - (y + z) = 0$$

hay $y^3 + z^3 + 3yz(y + z) - (y + z) = 0$

hay $y^3 + z^3 + (y + z)(3yz - 1) = 0$.

Vì $y$ và $z$ không phải là hai ẩn số độc lập nên đến đây ta buộc cho chúng mối liên hệ $3yz - 1 = 0$.

Vậy $y$ và $z$ phải nghiệm đúng hệ phương trình

$$\begin{cases} y^3 + z^3 = 0 \\ yz = \dfrac{1}{3}. \end{cases}$$

Vậy $y^3$ và $z^3$ có tổng và tích theo thứ tự bằng $0$ và $\dfrac{1}{27}$ nên là hai nghiệm của phương trình bậc hai

$$X^2 + \frac{1}{27} = 0.$$

Nhưng phương trình này có $0$ nghiệm (!). Trong tình hình đó, đã có ý kiến táo bạo là chấp nhận căn bậc hai của $-1$, qua đó mà có căn bậc hai của các số âm. Với kí hiệu $i = \sqrt{-1}$, việc giải phương trình $X^2 + \dfrac{1}{27} = 0$ cho ta hai nghiệm là

$$X_1 = y^3 = \frac{1}{3\sqrt{3}}i, \qquad X_2 = z^3 = -\frac{1}{3\sqrt{3}}i.$$

Còn phải tìm căn bậc ba của $i$ và $-i$. Chúng sẽ có dạng $m + ni$, trong đó $m$ và $n$ là hai số thực:

$$(m + ni)^3 = m^3 + 3m^2ni - 3mn^2 - n^3i = \pm i.$$

Với dấu $+$, ta được

$$\begin{aligned} m^3 - 3mn^2 &= 0 \qquad (a) \\ 3m^2n - n^3 &= 1 \qquad (b) \end{aligned}$$

Từ $(a)$ có $m = 0$ hoặc $m^2 = 3n^2$.

- Với $m = 0$, từ $(b)$ có $n^3 = -1$, nên $n = -1$, và ta có một căn bậc ba của $i$ là $-i$.
- Với $m^2 = 3n^2$ thì từ $(b)$ có $8n^3 = 1$ nên $n = \dfrac{1}{2}$ và $m = \dfrac{\pm\sqrt{3}}{2}$.

Vậy ngoài $-i$ ra, $i$ còn có hai căn bậc ba là $\dfrac{\sqrt{3} + i}{2}$ và $\dfrac{-\sqrt{3} + i}{2}$.

Do đó $y$ có ba giá trị là

$$-\frac{1}{\sqrt{3}}i; \qquad \frac{\sqrt{3} + i}{2\sqrt{3}}; \qquad \frac{-\sqrt{3} + i}{2\sqrt{3}}.$$

Phải lấy $y + z$ để có $x$, nhưng lấy $y$ nào cộng với $z$ nào? Do tích $yz$ phải bằng $\dfrac{1}{3}$ nên chỉ có ba cách chọn $y$ và $z$, đó là:

- $\dfrac{1}{\sqrt{3}}i$ và $-\dfrac{1}{\sqrt{3}}i$; thế thì $x = y + z = 0$.
- $\dfrac{\sqrt{3} + i}{2\sqrt{3}}$ và $-\dfrac{-\sqrt{3} + i}{2\sqrt{3}}$; thế thì $x = y + z = 1$.
- $\dfrac{-\sqrt{3} + i}{2\sqrt{3}}$ và $-\dfrac{\sqrt{3} + i}{2\sqrt{3}}$; thế thì $x = y + z = -1$.

Vậy số vô nghĩa đã giải quyết được bế tắc để tìm được đúng ba nghiệm $0, 1, -1$. Thật cứ y như trong chuyện thần thoại, cô tiên $i$ đã hóa phép cho việc giải phương trình $x^3 - x = 0$ được thông suốt.

---

Sau khi ba số $0$ đã ra mắt độc giả, ta hãy thử xem nếu chúng chụm lại với nhau thì toán học sẽ được cái gì?

Đã có hàm $a^x$ thì bây giờ có thể nghĩ đến hàm $e^x$. Nó có gì lạ? Đặt $y = e^x$ thì $\ln y = x$; đạo hàm cả hai vế, ta có $\dfrac{y'}{y} = 1$ tức $y' = y$. Vậy đạo hàm của $e^x$ lại là $e^x$. Bây giờ ta hãy tìm các hàm số $y$ thỏa mãn điều kiện sau đây:

$$y + y'' = 0.$$

Do $(e^x)' = e^x$ nên ta nghĩ đến hàm số $y = e^{Kx}$; khi đó $y'' = K^2 e^{Kx}$ và $y + y'' = (1 + K^2)e^{Kx}$. Để vế phải bằng $0$ ta phải lấy $K = \pm i$. Vậy bước đầu ta tìm được hai hàm số $y = e^{ix}$ và $y = e^{-ix}$ thỏa mãn điều kiện $y + y'' = 0$.

Nhưng một điều lạ lại xuất hiện; số mũ $0$ rồi lần lượt các số mũ âm, hữu tỉ, vô tỉ còn quan niệm được; bây giờ lại đến lượt cái số $i$ lạ lùng kia vắt vẻo ngồi vào vị trí số mũ thì thật là quá lạ. Hãy cứ dấn lên xem. Ta thấy ngay rằng $Ae^{ix} + Be^{-ix}$ trong đó $A$ và $B$ là hai hằng số bất kì cũng thỏa mãn điều kiện $y + y'' = 0$. Ta đã đi hơi xa với $e$ và $i$. Hãy trở về gần. Các hàm $y = \sin x$ và $y = \cos x$ cũng thỏa mãn điều kiện $y + y'' = 0$. Rộng ra thì hàm $y = C\sin x + D\cos x$ trong đó $C$ và $D$ là hai hằng số bất kì cũng thỏa mãn điều kiện $y + y'' = 0$.

Để xác định được $A, B, C, D$ thì phải chọn cho điều kiện ban đầu nghĩa là cho một giá trị $x_0$ của $x$ và yêu cầu các giá trị tương ứng của $y$ và $y'$ phải là những số $y_0, y'_0$ cho trước. Theo một lí thuyết chung thì khi đó, hàm $y$ là duy nhất. Ta hãy lấy $x_0 = 0$, $y_0 = 1$, $y'_0 = i$ để xem $A, B$ rồi $C, D$ bằng bao nhiêu. Thay $x = 0$ vào trong $y = Ae^{ix} + Be^{-ix}$ và vào trong $y' = iAe^{ix} - iBe^{-ix}$, ta được $1 = A + B$, $i = iA - iB$, từ đó suy ra $A = 1$, $B = 0$. Vậy hàm $y = e^{ix}$ thỏa mãn điều kiện ban đầu (khi $x = 0$) là $y = 1$, $y' = i$. Thay $x = 0$ vào trong $y = C\sin x + D\cos x$ và $y' = C\cos x - D\sin x$, ta được $D = 1$, $i = C$.

Vậy hàm $y = \cos x + i\sin x$ cũng thỏa mãn điều kiện ban đầu (khi $x = 0$) là $y = 1$, $y' = i$. Do tính duy nhất của $y$ khi đã xác định các điều kiện ban đầu, nên ta có

$$e^{ix} = \cos x + i\sin x \quad \text{và do đó} \quad e^{-ix} = \cos x - i\sin x$$

rồi suy ra

$$\cos x = \frac{e^{ix} + e^{-ix}}{2}; \qquad \sin x = \frac{e^{ix} - e^{-ix}}{2i}.$$

Thật lạ lùng! Không ai ngờ các hàm lượng giác $\sin x, \cos x$ rất thực tế lại có thể diễn tả thành hàm lũy thừa với sự giúp đỡ của $e$ và $i$. Nếu lấy công thức $e^{ix} = \cos x + i\sin x$ và cho $x = \pi$ thì ta được $e^{i\pi} = -1$, hay

$$e^{i\pi} + 1 = 0.$$

Thật tuyệt vời và lạ lùng. Năm số đặc biệt là $1, 0, \pi, e, i$ ra đời ở những thời đại rất khác nhau, với gốc tích rất khác nhau bỗng nhiên tụ hội lại trong công thức trên. Có thể ví công thức trên với một bản hòa tấu thật hay của năm nhạc cụ rất khác nhau: $1, 0, \pi, e, i$. Toán học thật là đẹp và nên thơ. Chưa hết đâu. Còn nhiều, nhiều lắm với $e$, với $i$. Xin hãy chờ học lên Đại học và cao hơn nữa. Xin tạm dừng ở đây với những bài học cần rút ra cho "cách học" nói chung và "cách học toán" nói riêng.

- **Không nên chỉ quan tâm đến kiến thức**, dù cho kiến thức là cần, thậm chí là hay, là lạ (như $e$ và $i$).
- **Nên chú ý rèn luyện tư duy.** Học được gì về tư duy ở bài này? Đó là bài học dân gian: *"Thất bại là mẹ đẻ của thành công"*, trong thất bại đã có mầm mống của sự thành công. Nói một cách bác học hơn thì: *"Thất bại và thành công là một cặp phạm trù đối lập"* cần khéo léo vận dụng để tránh bi quan khi thất bại, tránh chủ quan khi thành công.
- **Nên chú ý rèn luyện nhân cách.** Nhân cách nói đến trong bài này là *"Bản lĩnh kiên trì chân lí"*. Sau khi $i$ đã giải quyết được vấn đề giải phương trình bậc ba, nhiều người vẫn chưa chịu. Họ bảo "$i$" là cái gì? Nó là số hay không phải là số? Là số sao được khi nó không phải là kết quả của sự cân, đong, đo, đếm. Không phải là số sao nó dám trà trộn vào các số rồi nhảy múa như các số? Người đề xướng ra $i$ vẫn kiên trì chân lí và chiến thắng khi mà trong toán học đã có khái niệm toán tử. Ví dụ $2\vec{V}$ thì $2$ ở đây không phải là số (hai vectơ $\vec{V}$) mà là một kí hiệu để chỉ việc phải xây dựng một vectơ mới cùng phương, cùng hướng với $\vec{V}$ và dài gấp đôi $\vec{V}$; $i\vec{V}$ cũng chỉ việc phải xây dựng một vectơ mới bằng cách quay $\vec{V}$ đi một góc $90^\circ$, ngược chiều kim đồng hồ; $i^2\vec{V}$ sẽ chỉ việc phải quay liên tiếp hai lần, vị chi quay $180^\circ$ nên có $-\vec{V}$ tức $(-1)\vec{V}$, $i^2 = -1$ là thế. Toán học nhờ vậy mà đi xa.
