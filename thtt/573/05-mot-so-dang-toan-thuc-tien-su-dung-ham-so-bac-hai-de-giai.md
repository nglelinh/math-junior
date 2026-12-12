---
layout: thtt_article
title: "Một số dạng toán thực tiễn sử dụng hàm số bậc 2 để giải"
slug: "mot-so-dang-toan-thuc-tien-su-dung-ham-so-bac-hai-de-giai"
section: "Diễn đàn Dạy học Toán"
author: "Nguyễn Công Chuẩn (GV THPT chuyên, Đại học Vinh)"
issue: 573
month: 3
year: 2025
magazine_pages: "16–22"
pages: "16–22"
lang: vi
permalink: /thtt/573/mot-so-dang-toan-thuc-tien-su-dung-ham-so-bac-hai-de-giai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/sec-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Trong đề thi học sinh giỏi và đề thi tốt nghiệp THPT Quốc gia môn Toán những năm gần đây đã quan tâm nhiều đến các bài toán có nội dung thực tiễn. Trong các bộ SGK hiện hành theo chương trình Giáo dục phổ thông 2018 (như bộ *Kết nối tri thức với cuộc sống*, *Chân trời sáng tạo*, ...) cũng đã đề cập, nhấn mạnh đến những ví dụ, bài tập có nội dung gắn với thực tiễn. Đặc biệt đề minh họa thi tốt nghiệp THPT Quốc gia năm 2025, năm đầu tiên thực hiện chương trình GDPT 2018, các bài toán có nội dung thực tiễn được đưa vào khá nhiều.

Qua quá trình giảng dạy trên lớp tôi thấy các em lúng túng và gặp rất nhiều khó khăn khi giải dạng toán này. Để giúp các em ôn tập và chuẩn bị tốt cho kì thi sắp tới, bài viết này xin giới thiệu đến các em: *"Một số dạng toán thực tiễn sử dụng hàm số bậc hai để giải"*.

Để giải dạng toán này ta tiến hành qua các bước:
- Chọn hệ tọa độ phù hợp.
- Dịch bài toán sang ngôn ngữ tọa độ.
- Tìm hàm bậc hai $y = ax^2 + bx + c\ (P)$ thỏa mãn điều kiện bài toán.
- Tính các yếu tố mà bài toán yêu cầu.

*Chú ý:*
- Khi đỉnh của parabol $(P)$ nằm trên trục tung thì phương trình của $(P)$ có dạng $y = ax^2 + c$.
- Khi đỉnh của parabol $(P)$ nằm trên trục hoành thì phương trình của $(P)$ có dạng $y = a(x - x_0)^2$ ($x_0$ là hoành độ đỉnh của $(P)$).
- Đặc biệt khi đỉnh của parabol $(P)$ trùng với gốc tọa độ thì phương trình của $(P)$ có dạng $y = ax^2$.

Sau đây là các dạng toán thường gặp:

### 1. Giải các bài toán liên quan đến tính các yếu tố của parabol

**Bài 1.** *Một chiếc cổng hình parabol bao gồm một cửa chính hình chữ nhật ở giữa và hai cánh cửa phụ hai bên. Biết chiều cao cổng parabol là $4\text{ m}$ còn kích thước cửa ở giữa là $3\text{ m} \times 4\text{ m}$. Hãy tính khoảng cách giữa hai điểm $A$ và $B$ (xem hình vẽ).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai1.svg' | relative_url }}" alt="Hình vẽ Bài 1 — Chiếc cổng hình parabol và hệ trục tọa độ Oxy">
</figure>

**Lời giải.** Chọn hệ trục tọa độ $Oxy$ như hình vẽ. Do đỉnh của parabol $(P)$ thuộc trục $Oy$ nên phương trình $(P): y = ax^2 + c$ với $a < 0$.

Chiều cao của cổng parabol là $4\text{ m}$ nên tọa độ đỉnh của $(P)$ là $G(0; 4)$. Thế vào $(P)$ ta được:
$$4 = a \cdot 0^2 + c \Rightarrow c = 4 \Rightarrow (P): y = ax^2 + 4.$$
Kích thước cửa ở giữa là $3\text{ m} \times 4\text{ m}$ nên $E(2; 3) \in (P) \Rightarrow 3 = a \cdot 2^2 + 4 \Leftrightarrow a = -\dfrac{1}{4}$.

Vậy $(P): y = -\dfrac{1}{4}x^2 + 4$. $A$ và $B$ là giao điểm của $(P)$ và trục hoành. Phương trình hoành độ giao điểm của $(P)$ và trục hoành:
$$-\frac{1}{4}x^2 + 4 = 0 \Leftrightarrow \left[ \begin{aligned} &x = 4 \\ &x = -4 \end{aligned} \right.$$
nên $A(-4; 0), B(4; 0)$. Suy ra $AB = 8\text{ m}$.

---

**Bài 2.** *Một chiếc cầu được bắc qua sông. Để trợ lực cho cây cầu, người ta làm một vòm đỡ cong hình parabol. Với hệ trục tọa độ $xOh$ được gắn vào như hình vẽ, biết rằng khoảng cách giữa $2$ chân của vòm đỡ là $AB = 60\text{ m}$. Khoảng cách từ chân cầu (điểm $C$) tới điểm $O$ là $7\text{ m}$. Tại một điểm cách chân cầu (điểm $C$) $17\text{ m}$, người ta đo được khoảng cách từ mặt cầu xuống vòm đỡ là $5\text{ m}$. Tìm chiều cao tối đa $h_{\max}$ của vòm đỡ (khoảng cách từ đỉnh vòm đến đường thẳng $AB$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2 — Vòm đỡ cong hình parabol dưới mặt cầu">
</figure>

**Lời giải.** Parabol $h(x)$ có đỉnh nằm trên trục $Ox$ và nằm hoàn toàn dưới trục $Ox$ với hệ tọa độ như hình vẽ nên suy ra phương trình của $h(x)$ có dạng $h(x) = a(x - x_0)^2$ với $a < 0$. Do $AB = 60$ nên hoành độ của đỉnh parabol là $30$. Do đó $x_0 = 30$.

Vậy $h(x) = a(x - 30)^2$. Ta có $OE = 17 - 7 = 10$, suy ra tọa độ điểm $F$ nằm trên parabol là $F(10; -5)$. Thay tọa độ $F(10; -5)$ vào phương trình parabol ta có:
$$-5 = a(10 - 30)^2 \Leftrightarrow a = -\frac{1}{80}.$$
Ta có phương trình parabol là: $h(x) = -\dfrac{1}{80}(x - 30)^2$.
Độ dài $h_{\max}$ của vòm đỡ cũng chính là độ dài đoạn $OA$. Ta có:
$$OA = |h(0)| = \left|-\frac{1}{80}(0 - 30)^2\right| = \frac{90}{8} = 11{,}25\text{ m}.$$

---

**Bài 3** *(Đề thi chọn học sinh giỏi tỉnh lớp 10, năm học 2023 – 2024, tỉnh Hà Nam).* *Cổng vòm hoa tại một lễ cưới có hình dạng là đường parabol. Biết khoảng cách giữa hai chân cổng vòm hoa là $3{,}2\text{ m}$. Tại vị trí trên cổng vòm hoa có độ cao $2\text{ m}$ so với mặt đất người ta thả một sợi dây chạm đất cách chân $A$ của cổng vòm hoa một đoạn $1\text{ m}$ (hình vẽ). Tính chiều cao của cổng vòm hoa (làm tròn đến hàng phần trăm).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai3.svg' | relative_url }}" alt="Hình vẽ Bài 3 — Cổng vòm hoa hình parabol và hệ trục tọa độ Oxy">
</figure>

**Lời giải.** Chọn hệ trục tọa độ như hình vẽ, ta có: $A(0; 0)$, $B(1; 2)$, $C\left(\dfrac{16}{5}; 0\right)$. Parabol $(P): y = ax^2 + bx + c$ với $a, b, c \in \mathbb{R}$ và $a < 0$.
Vì $(P)$ đi qua các điểm $A(0; 0), B(1; 2), C\left(\dfrac{16}{5}; 0\right)$ nên ta có:
$$\begin{cases} 0 = a \cdot 0^2 + b \cdot 0 + c \\ 0 = a \cdot \left(\dfrac{16}{5}\right)^2 + b \cdot \dfrac{16}{5} + c \\ 2 = a \cdot 1^2 + b \cdot 1 + c \end{cases} \Leftrightarrow \begin{cases} c = 0 \\ \dfrac{256a}{25} + \dfrac{16b}{5} = 0 \\ a + b = 2 \end{cases} \Leftrightarrow a = -\frac{10}{11};\ b = \frac{32}{11};\ c = 0 \Rightarrow (P): y = -\frac{10}{11}x^2 + \frac{32}{11}x.$$
Chiều cao của cổng vòm hoa là:
$$y\left(-\frac{b}{2a}\right) = y\left(\frac{8}{5}\right) = -\frac{10}{11}\left(\frac{8}{5}\right)^2 + \frac{32}{11} \cdot \frac{8}{5} = \frac{128}{55} \approx 2{,}33\text{ (m)}.$$

---

**Bài 4.** *Khi một quả bóng được đá lên, nó sẽ đạt đến độ cao nào đó rồi rơi xuống. Biết quỹ đạo của quả bóng là một cung parabol trong mặt phẳng tọa độ $Oth$ (như hình vẽ), trong đó $t$ là thời gian (tính bằng giây) kể từ khi quả bóng được đá lên, $h$ là độ cao (tính bằng mét) của quả bóng. Giả thiết rằng quả bóng được đá lên từ độ cao $1{,}2\text{ m}$. Sau đó $1$ giây nó đạt độ cao $8{,}5\text{ m}$ và sau $2$ giây khi đá lên nó ở độ cao $6\text{ m}$. Tính độ cao lớn nhất mà quả bóng đạt được (làm tròn đến hàng phần chục).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai4.svg' | relative_url }}" alt="Hình vẽ Bài 4 — Quỹ đạo parabol của quả bóng trong mặt phẳng Oth">
</figure>

**Lời giải.** Gọi parabol $(P): h(t) = at^2 + bt + c$. Do $(P)$ đi qua các điểm $A(0; 1{,}2)$, $B(1; 8{,}5)$, $C(2; 6)$ nên ta có hệ:
$$\begin{cases} c = 1{,}2 \\ a + b + c = 8{,}5 \\ 4a + 2b + c = 6 \end{cases} \Leftrightarrow \begin{cases} c = 1{,}2 \\ a + b = 7{,}3 \\ 2a + b = 2{,}4 \end{cases} \Leftrightarrow \begin{cases} a = -4{,}9 \\ b = 12{,}2 \\ c = 1{,}2. \end{cases}$$
Suy ra $h(t) = -4{,}9t^2 + 12{,}2t + 1{,}2$.
Chiều cao lớn nhất mà quả bóng đạt được là:
$$h\left(\frac{61}{49}\right) = \frac{4309}{490} \approx 8{,}8\text{ m}.$$

### 2. Giải các bài toán liên quan đến tính diện tích hình phẳng

**Bài 5** *(Đề minh họa thi tốt nghiệp THPT Quốc gia năm 2025).* *Một khu sinh hoạt cộng đồng được thiết kế dạng hình chữ nhật chiều rộng $60\text{ m}$, chiều dài $80\text{ m}$, gồm phần sân chơi ở giữa (tô màu đậm) và hai phần trồng hoa đối xứng ở hai đầu. Mỗi phần trồng hoa có biên cong là một cung parabol với đỉnh nằm trên trục đối xứng của hình chữ nhật, cách trung điểm cạnh tương ứng một đoạn $20\text{ m}$ (xem hình vẽ). Hãy tính diện tích phần sân chơi theo mét vuông.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai5.svg' | relative_url }}" alt="Hình vẽ Bài 5 — Khu sinh hoạt cộng đồng với hai phần parabol trồng hoa">
</figure>

**Lời giải.**

- **Cách 1:** Chọn hệ trục tọa độ $Oxy$ sao cho trục $Ox$ trùng với cạnh đáy dưới và trục $Oy$ là trục đối xứng dọc. Do đỉnh parabol $(P)$ thuộc trục $Oy$ nên phương trình của $(P)$ là $y = ax^2 + c$. Vì $(P)$ đi qua các điểm $A(0; 20)$, $B(30; 0)$ nên ta có hệ:
  $$\begin{cases} c = 20 \\ 900a + c = 0 \end{cases} \Leftrightarrow \begin{cases} a = -\dfrac{1}{45} \\ c = 20. \end{cases}$$
  Suy ra $(P): y = -\dfrac{1}{45}x^2 + 20$. Do tính đối xứng nên diện tích phần trồng hoa là:
  $$S_1 = 2\int_{-30}^{30} \left(-\frac{1}{45}x^2 + 20\right)dx = 1600\text{ m}^2.$$
  Diện tích hình chữ nhật là $S = 60 \cdot 80 = 4800\text{ m}^2$. Diện tích của phần sân chơi là $S_2 = S - S_1 = 3200\text{ m}^2$.

- **Cách 2:** Chọn gốc tọa độ $O$ tại tâm hình chữ nhật. Khi đó $(P_1): y = ax^2 + c$ đi qua $A(0; 20)$ và $B(30; 40)$, suy ra:
  $$\begin{cases} c = 20 \\ 900a + c = 40 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{45} \\ c = 20. \end{cases}$$
  Suy ra $(P_1): y = \dfrac{1}{45}x^2 + 20$. Tương tự $(P_2): y = -\dfrac{1}{45}x^2 - 20$. Vậy diện tích phần sân chơi là:
  $$S = \int_{-30}^{30} \left[\left(\frac{1}{45}x^2 + 20\right) - \left(-\frac{1}{45}x^2 - 20\right)\right]dx = \int_{-30}^{30} \left(\frac{2}{45}x^2 + 40\right)dx = 3200\text{ m}^2.$$

**Chú ý:** Xét hình phẳng có phần biên cong là một phần của parabol chiều cao $h$, khoảng cách giữa hai chân là $m$. Chọn hệ trục tọa độ với đỉnh $A(0; h)$ và hai chân $C\left(-\dfrac{m}{2}; 0\right)$, $B\left(\dfrac{m}{2}; 0\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-chuy.svg' | relative_url }}" alt="Hình vẽ Chú ý — Công thức diện tích hình phẳng giới hạn bởi cung parabol">
</figure>

Từ $(P): y = ax^2 + c$ đi qua $A(0; h)$ và $B\left(\dfrac{m}{2}; 0\right)$ ta có $c = h,\ a = -\dfrac{4h}{m^2}$, suy ra $(P): y = -\dfrac{4h}{m^2}x^2 + h$. Diện tích hình phẳng được tính theo công thức:
$$S = \int_{-\frac{m}{2} }^{\frac{m}{2} } \left(-\frac{4h}{m^2}x^2 + h\right)dx = \left.\left(-\frac{4h}{3m^2}x^3 + hx\right)\right|_{-\frac{m}{2} }^{\frac{m}{2} } = \frac{2}{3}mh.$$
Áp dụng công thức này cho Bài 5 ta có ngay diện tích phần sân chơi là:
$$S = 60 \cdot 80 - 2\left(\frac{2}{3} \cdot 60 \cdot 20\right) = 3200\text{ m}^2.$$

---

**Bài 7.** *Người ta dự định lắp kính cho cửa của một mái vòm có dạng hình parabol. Hãy tính diện tích mặt kính cần lắp vào, biết rằng vòm cửa cao $21\text{ m}$ và rộng $70\text{ m}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7 — Mái vòm kính hình parabol cao 21 m và rộng 70 m">
</figure>

**Lời giải.** Áp dụng công thức nêu ở phần chú ý ta có ngay diện tích mặt kính cần lắp là:
$$S = \frac{2}{3} \cdot 70 \cdot 21 = 980\text{ m}^2.$$

---

**Bài 8.** *Một cái cổng hình parabol như hình vẽ. Chiều cao $GH = 4\text{ m}$, chiều rộng $AB = 4\text{ m}$, $AC = BD = 0{,}9\text{ m}$. Người ta làm hai cánh cổng khi đóng lại là hình chữ nhật $CDEF$ (phần tô đậm) có giá $1\,200\,000\text{ đồng/m}^2$, còn các phần để trắng làm xiên hoa có giá $900\,000\text{ đồng/m}^2$. Hỏi tổng chi phí để làm cái cổng là bao nhiêu? (Làm tròn đến hàng trăm nghìn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai8.svg' | relative_url }}" alt="Hình vẽ Bài 8 — Cổng hình parabol và hệ trục Hxy">
</figure>

**Lời giải.** Chọn hệ tọa độ $Hxy$ như hình vẽ. Do đỉnh parabol $(P)$ thuộc trục $Oy$ nên phương trình của $(P)$ là $y = ax^2 + c$. Từ giả thiết suy ra $(P)$ đi qua các điểm $G(0; 4)$, $B(2; 0)$ nên ta có hệ:
$$\begin{cases} c = 4 \\ a \cdot 4 + c = 0 \end{cases} \Leftrightarrow \begin{cases} a = -1 \\ c = 4. \end{cases}$$
Suy ra $(P): y = -x^2 + 4$. Từ giả thiết suy ra hoành độ điểm $D$ là $x = 1{,}1$. Suy ra $DE = CF = y(1{,}1) = 2{,}79\text{ m}$.
Diện tích của cái cổng hình parabol là:
$$S = \frac{2}{3} \cdot 4 \cdot 4 = \frac{32}{3}\text{ m}^2.$$
Diện tích của hai cánh cổng là $S_{CDEF} = 2{,}2 \cdot 2{,}79 = 6{,}138 \approx 6{,}14\text{ m}^2$.
Diện tích làm xiên hoa là $S_{xh} = S - S_{CDEF} = \dfrac{32}{3} - 6{,}138 \approx 4{,}53\text{ m}^2$.
Tổng chi phí để làm cái cổng như bài toán yêu cầu là:
$$1\,200\,000 \cdot 6{,}14 + 900\,000 \cdot 4{,}53 \approx 11\,400\,000\text{ đồng}.$$

### 3. Giải các bài toán liên quan đến tính thể tích

**Bài 9.** *Để chuẩn bị cho hội trại do Đoàn trường tổ chức, lớp 12A dự định dựng một cái lều trại có dạng hình parabol như hình vẽ. Nền của lều trại là một hình chữ nhật có kích thước bề ngang $3\text{ m}$, chiều dài $6\text{ m}$, đỉnh trại cách nền $3\text{ m}$. Tính thể tích phần không gian bên trong lều trại.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai9.svg' | relative_url }}" alt="Hình vẽ Bài 9 — Lều trại hình parabol và hệ trục tọa độ Oxy">
</figure>

**Lời giải.** Chọn hệ trục tọa độ như hình vẽ. Xét mặt phẳng $(P)$ vuông góc với trục $Ox$ tại điểm có hoành độ $x\ (0 \le x \le 6)$. Thiết diện thu được là hình phẳng có đường biên cong là đường parabol có chiều cao $3\text{ m}$, khoảng cách hai chân là $3\text{ m}$.
Diện tích thiết diện thu được là $S(x) = \dfrac{2}{3} \cdot 3 \cdot 3 = 6\text{ m}^2$.
Thể tích cần tìm là:
$$V = \int_0^6 S(x)\,dx = \int_0^6 6\,dx = 36\text{ m}^3.$$

---

**Bài 10.** *Một thùng rượu vang có bán kính các đáy là $30\text{ cm}$, thiết diện vuông góc với trục và cách đều hai đáy có bán kính là $40\text{ cm}$, chiều cao thùng rượu là $1\text{ m}$. Biết rằng mặt phẳng chứa trục và cắt mặt xung quanh thùng rượu là các đường parabol. Hỏi thùng rượu vang như trên chứa được bao nhiêu lít rượu vang (làm tròn đến hàng phần chục)?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/photo-05-thung-ruou.webp' | relative_url }}" alt="Ảnh minh họa thùng rượu vang">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai10.svg' | relative_url }}" alt="Hình vẽ Bài 10 — Thiết diện qua trục của thùng rượu vang trong hệ trục Oxy">
</figure>

**Lời giải.** Đổi $30\text{ cm} = 0{,}3\text{ m};\ 40\text{ cm} = 0{,}4\text{ m}$.
Gọi phương trình parabol $(P)$ có đỉnh $S(0; 0{,}4)$ và đi qua điểm $A(0{,}5; 0{,}3)$ có dạng $y = ax^2 + c\ (a \ne 0)$. Từ giả thiết trên ta dễ dàng tìm được phương trình của $(P): y = -\dfrac{2}{5}x^2 + \dfrac{2}{5}$.
Thể tích của thùng rượu chính bằng thể tích của khối tròn xoay tạo thành khi cho hình phẳng giới hạn bởi các đường $y = -\dfrac{2}{5}x^2 + \dfrac{2}{5};\ y = 0;\ x = -0{,}5;\ x = 0{,}5$ quay quanh trục $Ox$. Thể tích thùng rượu bằng:
$$V = \pi \int_{-0{,}5}^{0{,}5} \left(-\frac{2}{5}x^2 + \frac{2}{5}\right)^2 dx = \frac{203\pi}{1500} \approx 0{,}4255\text{ m}^3 \approx 425{,}5\text{ (lít)}.$$

### 4. Giải các bài toán tính quãng đường đi được, biết đồ thị vận tốc có dạng hình parabol

**Bài 11** *(Đề thi tốt nghiệp THPT Quốc gia, năm 2017, mã đề 103).* *Một vật chuyển động trong $4$ giờ với đồ thị vận tốc $v\text{ (km/h)}$ theo thời gian $t\text{ (h)}$ như hình vẽ: trong $3$ giờ đầu là một phần parabol có đỉnh $I(2; 9)$ và trục đối xứng song song trục tung, giờ thứ tư là một đoạn thẳng song song trục hoành. Tính quãng đường $s$ vật đi được trong $4$ giờ đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai11.svg' | relative_url }}" alt="Hình vẽ Bài 11 — Đồ thị vận tốc dạng parabol đỉnh I(2; 9) trong 4 giờ">
</figure>

**Lời giải.** Gọi $(P): y = ax^2 + bx + c\ (a \ne 0)$. Vì $(P)$ qua $O(0; 0)$ và có đỉnh $I(2; 9)$ nên ta có hệ:
$$\begin{cases} c = 0 \\ -\dfrac{b}{2a} = 2 \\ 4a + 2b + c = 9 \end{cases} \Leftrightarrow \begin{cases} a = -\dfrac{9}{4} \\ b = 9 \\ c = 0. \end{cases}$$
Phương trình của $(P)$ là $y = -\dfrac{9}{4}x^2 + 9x$. Ngoài ra tại $x = 3$ ta có $y = \dfrac{27}{4}$.
Vậy quãng đường cần tìm là:
$$S = \int_0^3 \left(-\frac{9}{4}x^2 + 9x\right)dx + \int_3^4 \frac{27}{4}\,dx = 27\text{ (km)}.$$

---

**Bài 12.** *Cho đồ thị biểu thị vận tốc của hai chất điểm $A$ và $B$ xuất phát cùng lúc, bên cạnh nhau và cùng trên một con đường. Biết đồ thị biểu diễn vận tốc của chất điểm $A$ là một parabol, đồ thị biểu diễn vận tốc chất điểm $B$ là một đường thẳng. Hỏi sau khi đi được $3$ giây, khoảng cách của hai chất điểm là bao nhiêu mét?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bai12.svg' | relative_url }}" alt="Hình vẽ Bài 12 — Đồ thị vận tốc v_A (parabol) và v_B (đường thẳng)">
</figure>

**Lời giải.** Gọi $(P): v_A(t) = at^2 + bt + c$. Từ đồ thị ta có hệ:
$$\begin{cases} c = 0 \\ 9a + 3b + c = 60 \\ 16a + 4b + c = 0 \end{cases} \Leftrightarrow \begin{cases} a = -20 \\ b = 80 \\ c = 0. \end{cases}$$
Suy ra $v_A(t) = -20t^2 + 80t$. Quãng đường chất điểm $A$ đi được sau $3$ giây là:
$$S_A = \int_0^3 (-20t^2 + 80t)\,dt = 180\text{ m}.$$
Gọi $v_B(t) = mt + n$. Từ đồ thị ta có hệ:
$$\begin{cases} n = 0 \\ 3m + n = 60 \end{cases} \Leftrightarrow \begin{cases} m = 20 \\ n = 0. \end{cases}$$
Suy ra $v_B(t) = 20t$. Quãng đường chất điểm $B$ đi được sau $3$ giây là:
$$S_B = \int_0^3 20t\,dt = 90\text{ m}.$$
Khoảng cách giữa hai chất điểm sau $3$ giây là: $|S_A - S_B| = |180 - 90| = 90\text{ m}$.

---

### Sau đây là một số bài tập tự luyện

**Bài 1.** Hình dưới minh họa mặt cắt đứng của một bức tường cũ có dạng hình chữ nhật với một cổng ra vào có dạng hình parabol với các kích thước được cho như trong hình đó ($2\text{ m},\ 4\text{ m},\ 2\text{ m}$, chiều cao tường $10\text{ m}$, chiều cao cổng $4{,}8\text{ m}$). Người ta dự định sơn lại mặt ngoài của bức tường đó. Chi phí để sơn bức tường là $15\,000\text{ đồng/m}^2$. Tổng chi phí để sơn lại toàn bộ mặt ngoài của bức tường đó sẽ là bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt1.svg' | relative_url }}" alt="Hình vẽ Bài tập 1 — Mặt cắt đứng bức tường có cổng hình parabol">
</figure>

**Bài 2.** Dây truyền đỡ trên cầu treo có dạng parabol $ACB$ như hình dưới. Đầu cuối của dây được gắn vào các điểm $A, B$ trên mỗi trụ $AA'$ và $BB'$ với độ cao $30\text{ m}$. Chiều dài đoạn $A'B'$ trên nền cầu bằng $200\text{ m}$. Độ cao ngắn nhất của dây truyền trên cầu là $OC = 5\text{ m}$. Gọi $K', J', I', O, H', P', Q'$ là các điểm chia đoạn $A'B'$ thành các phần bằng nhau. Các thanh thẳng đứng nối nền cầu với đáy dây truyền: $KK', JJ', II', OC, HH', PP', QQ'$ gọi là các dây cáp treo. Tính tổng độ dài của các dây cáp treo?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt2.svg' | relative_url }}" alt="Hình vẽ Bài tập 2 — Dây cáp treo cầu hình parabol ACB">
</figure>

**Bài 3** *(Đề thi tốt nghiệp THPT Quốc gia, năm 2017, mã đề 101).* Một vật chuyển động trong $3$ giờ với đồ thị vận tốc $v\text{ (km/h)}$ theo thời gian $t\text{ (h)}$ như hình dưới: trong $1$ giờ đầu là một phần parabol có đỉnh $I(2; 9)$ và trục đối xứng song song trục tung, $2$ giờ còn lại là đoạn thẳng song song trục hoành. Tính quãng đường $s$ vật di chuyển được trong $3$ giờ đó (làm tròn đến hàng phần trăm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt3.svg' | relative_url }}" alt="Hình vẽ Bài tập 3 — Đồ thị vận tốc parabol đỉnh I(2; 9) trong 3 giờ">
</figure>

**Bài 4.** Một hoa văn trang trí được tạo ra từ một miếng bìa mỏng hình vuông cạnh $10\text{ cm}$ bằng cách khoét bỏ đi bốn phần bằng nhau có hình dạng parabol như hình dưới. Biết rằng $AB = 5\text{ cm}$, đồng thời $OH = 4\text{ cm}$. Tính diện tích bề mặt hoa văn đó?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt4.svg' | relative_url }}" alt="Hình vẽ Bài tập 4 — Hoa văn hình vuông khoét bốn phần parabol">
</figure>

**Bài 5.** Một viên gạch hoa hình vuông có cạnh $40\text{ cm}$. Người ta thiết kế sử dụng bốn đường parabol có chung đỉnh tại tâm của viên gạch để tạo ra bốn cánh hoa (được tô đậm như hình vẽ dưới). Tính diện tích mỗi cánh hoa của viên gạch.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt5.svg' | relative_url }}" alt="Hình vẽ Bài tập 5 — Viên gạch hoa bốn cánh parabol">
</figure>

**Bài 6.** Bạn An có các tấm thẻ hình chữ nhật có kích thước khác nhau nhưng có cùng chu vi là $6\text{ cm}$. Trên mỗi tấm thẻ An vẽ một hình parabol có đỉnh trùng với trung điểm một cạnh của tấm thẻ như hình dưới. Hỏi diện tích của hình parabol lớn nhất mà An vẽ được bằng bao nhiêu xentimét vuông?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt6.svg' | relative_url }}" alt="Hình vẽ Bài tập 6 — Tấm thẻ hình chữ nhật vẽ cung parabol">
</figure>

**Bài 7.** Nhà ông An cần sơn mặt trước của cái cổng như hình bên, các đường cong có dạng parabol với các kích thước được cho như hình vẽ (parabol ngoài cao $8\text{ m}$, rộng $4\text{ m}$; parabol trong cao $6\text{ m}$, rộng $3\text{ m}$). Biết giá thuê nhân công là $100\,000\text{ đồng/m}^2$. Hỏi ông An cần phải trả cho bên thi công bao nhiêu tiền để sơn cổng (số tiền được làm tròn đến hàng nghìn).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt7.svg' | relative_url }}" alt="Hình vẽ Bài tập 7 — Mặt trước cổng hình vành parabol">
</figure>

**Bài 8.** Một mảnh vườn toán học có dạng hình chữ nhật, chiều dài là $16\text{ m}$ và chiều rộng là $8\text{ m}$. Các nhà toán học dùng hai đường parabol. Mỗi parabol có đỉnh là trung điểm của chiều dài hình chữ nhật và đi qua hai mút của cạnh đối diện, phần mảnh vườn nằm ở miền trong của hai parabol (phần tô đậm như hình vẽ) được trồng hoa hồng. Biết chi phí để trồng hoa là $45\,000\text{ đồng/m}^2$. Hỏi các nhà toán học phải chi bao nhiêu tiền để trồng hoa trên mảnh vườn đó? (số tiền được làm tròn đến hàng nghìn).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt8.svg' | relative_url }}" alt="Hình vẽ Bài tập 8 — Mảnh vườn hình chữ nhật với hai parabol giao nhau">
</figure>

**Bài 9.** Có một vật thể là hình tròn xoay có dạng giống như một cái ly như hình vẽ. Người ta đo được đường kính của miệng ly là $4\text{ cm}$ và chiều cao là $6\text{ cm}$. Biết rằng thiết diện của chiếc ly cắt bởi mặt phẳng đối xứng là một parabol. Tính thể tích của vật thể đã cho.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-05-bt9.svg' | relative_url }}" alt="Hình vẽ Bài tập 9 — Chiếc ly tròn xoay thiết diện parabol">
</figure>
