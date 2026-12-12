---
layout: thtt_article
title: "Xác suất có điều kiện (kỳ 1)"
slug: "xac-suat-co-dieu-kien-ky-1"
section: "Diễn đàn Dạy học Toán"
author: "Trần Quang Thuận (GV Vinschool Ocean Park, Hà Nội) – Hà Văn Thắng (GV THPT Ngô Sĩ Liên, Bắc Giang)"
issue: 575
month: 5
year: 2025
magazine_pages: "19–25"
pages: "19–25"
lang: vi
permalink: /thtt/575/xac-suat-co-dieu-kien-ky-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Xác suất – Thống kê là một nội dung quan trọng trong chương trình môn Toán THPT, trong đó xác suất có điều kiện là mảng kiến thức mới giúp học sinh nắm sâu hơn về xác suất và ứng dụng thực tiễn. Bài viết hệ thống hóa kiến thức cơ bản, phân dạng bài tập và phương pháp giải về xác suất có điều kiện (tham khảo bộ SGK *Kết nối tri thức với cuộc sống* và *Chân trời sáng tạo*).

## I. Một số công thức cần nhớ

Xét các biến cố liên quan đến phép thử ngẫu nhiên $T$ có không gian mẫu $\Omega$ hữu hạn gồm các kết quả đồng khả năng.

### 1) Xác suất của biến cố

- Tập rỗng $\varnothing$ là biến cố không thể, $\Omega$ là biến cố chắc chắn, $\overline{A} = \Omega \setminus A$ là biến cố đối của $A$.
- $P(A) = \dfrac{n(A)}{n(\Omega)}$, thỏa mãn $P(\varnothing) = 0$, $P(\Omega) = 1$, $0 \le P(A) \le 1$, và $P(\overline{A}) = 1 - P(A)$.

### 2) Biến cố hợp, biến cố giao. Hai biến cố xung khắc

- Biến cố hợp $C = A \cup B$: "$A$ hoặc $B$ xảy ra".
- Biến cố giao $D = A \cap B$ (hay $AB$): "$A$ và $B$ đồng thời xảy ra". Nếu $A \cap B = \varnothing$ thì $A, B$ xung khắc.
- Công thức cộng xác suất: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Nếu $A, B$ xung khắc thì $P(A \cup B) = P(A) + P(B)$.

### 3) Xác suất có điều kiện

Xác suất của biến cố $A$ với điều kiện biến cố $B$ đã xảy ra kí hiệu là $P(A \mid B)$. Nếu $P(B) > 0$ thì:

$$P(A \mid B) = \frac{P(AB)}{P(B)} = \frac{n(A \cap B)}{n(B)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig01.svg' | relative_url }}" alt="Sơ đồ Venn minh họa xác suất có điều kiện P(A|B)">
</figure>

- **Công thức nhân xác suất:** $P(AB) = P(A) \cdot P(B \mid A) = P(B) \cdot P(A \mid B)$.
- **Biến cố đối trong không gian mẫu thu hẹp:** $P(A \mid B) + P(\overline{A} \mid B) = 1$.

### 4) Hai biến cố độc lập

Với $0 < P(A) < 1$ và $0 < P(B) < 1$, hai biến cố $A$ và $B$ độc lập khi và chỉ khi $P(AB) = P(A) \cdot P(B) \Leftrightarrow P(A) = P(A \mid B) = P(A \mid \overline{B})$ và $P(B) = P(B \mid A) = P(B \mid \overline{A})$.

### 5) Công thức xác suất toàn phần và công thức Bayes

**a) Công thức xác suất toàn phần:**

- Với hệ $2$ biến cố cơ sở $B, \overline{B}$ ($0 < P(B) < 1$):

$$P(A) = P(AB) + P(A\overline{B}) = P(B) \cdot P(A \mid B) + P(\overline{B}) \cdot P(A \mid \overline{B}).$$

- Với hệ $3$ biến cố cơ sở $A_1, A_2, A_3$ đôi một xung khắc và $A_1 \cup A_2 \cup A_3 = \Omega$:

$$P(B) = P(A_1 B) + P(A_2 B) + P(A_3 B) = P(B \mid A_1)P(A_1) + P(B \mid A_2)P(A_2) + P(B \mid A_3)P(A_3).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig02.svg' | relative_url }}" alt="Sơ đồ phân hoạch không gian mẫu cho công thức xác suất toàn phần">
</figure>

**b) Công thức Bayes:** Với $P(A) > 0, P(B) > 0$:

$$P(B \mid A) = \frac{P(B) \cdot P(A \mid B)}{P(A)} = \frac{P(B) \cdot P(A \mid B)}{P(B) \cdot P(A \mid B) + P(\overline{B}) \cdot P(A \mid \overline{B})}.$$

## II. Một số dạng toán

### Dạng 1. Sử dụng các công thức tính xác suất

**Thí dụ 1.** *Cho hai biến cố $A, B$ có $P(A) = 0{,}4$; $P(B) = 0{,}6$; $P(AB) = 0{,}2$. Tính $P(A \mid B)$; $P(B \mid A)$.*

**Lời giải.** $P(A \mid B) = \dfrac{P(AB)}{P(B)} = \dfrac{0{,}2}{0{,}6} = \dfrac{1}{3}$; $P(B \mid A) = \dfrac{P(BA)}{P(A)} = \dfrac{0{,}2}{0{,}4} = 0{,}5$.

**Thí dụ 2.** *Cho hai biến cố độc lập $A, B$ với $P(A) = 0{,}8$; $P(B) = 0{,}25$. Tính $P(A \mid B)$.*

**Lời giải.** Vì $A, B$ độc lập nên $P(AB) = P(A) \cdot P(B) = 0{,}8 \cdot 0{,}25 = 0{,}2$. Suy ra $P(A \mid B) = \dfrac{0{,}2}{0{,}25} = 0{,}8$.

**Thí dụ 3.** *Cho hai biến cố $A, B$ có $P(A) = 0{,}6$; $P(B) = 0{,}8$; $P(AB) = 0{,}4$. Tính $P(\overline{B} \mid A)$.*

**Lời giải.** Theo công thức xác suất toàn phần: $P(A) = P(A\overline{B}) + P(AB) \Rightarrow P(A\overline{B}) = 0{,}6 - 0{,}4 = 0{,}2$. Do đó $P(\overline{B} \mid A) = \dfrac{P(A\overline{B})}{P(A)} = \dfrac{0{,}2}{0{,}6} = \dfrac{1}{3}$.

**Thí dụ 4.** *Cho $A, B$ là hai biến cố độc lập với $P(A) = 0{,}5$; $P(B) = 0{,}6$. Tính $P(B \mid (A \cup \overline{B}))$.*

**Lời giải.** Ta có $B \cap (A \cup \overline{B}) = BA$, nên $P(B \cap (A \cup \overline{B})) = P(B)P(A) = 0{,}6 \cdot 0{,}5 = 0{,}3$. Lại có $P(A \cup \overline{B}) = P(A) + P(\overline{B}) - P(A)P(\overline{B}) = 0{,}5 + 0{,}4 - 0{,}5 \cdot 0{,}4 = 0{,}7$. Suy ra $P(B \mid (A \cup \overline{B})) = \dfrac{0{,}3}{0{,}7} = \dfrac{3}{7}$.

### Dạng 2. Sử dụng định nghĩa xác suất có điều kiện (Sơ đồ Venn)

**Thí dụ 1.** *Một kỳ kiểm tra Toán THPT có $500$ học sinh ($220$ nam, $280$ nữ), trong đó có $150$ học sinh đạt điểm giỏi ($65$ nam, $85$ nữ). Chọn ngẫu nhiên $1$ học sinh. Tính xác suất để:*

1) *Học sinh đó đạt điểm giỏi, biết là nữ.*
2) *Học sinh đó không đạt điểm giỏi, biết là nữ.*
3) *Học sinh đó là nam, biết đạt điểm giỏi.*
4) *Học sinh đó là nữ, biết không đạt điểm giỏi.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig03.svg' | relative_url }}" alt="Sơ đồ Venn Thí dụ 1 Dạng 2 — Nam, Nữ và Điểm giỏi">
</figure>

1) $P_1 = \dfrac{85}{280} = \dfrac{17}{56}$.
2) $P_2 = \dfrac{280 - 85}{280} = \dfrac{39}{56}$.
3) $P_3 = \dfrac{65}{150} = \dfrac{13}{30}$.
4) $P_4 = \dfrac{280 - 85}{500 - 150} = \dfrac{195}{350} = \dfrac{39}{70}$. *(Lưu ý: bản in ghi $37/70$, kết quả rút gọn đúng của $195/350$ là $39/70$).*

**Thí dụ 2.** *Kiểm định dụng cụ test sốt xuất huyết trên $9000$ người gồm $1500$ người bị nhiễm ($1140$ dương tính) và $7500$ người không bị nhiễm ($525$ dương tính). Chọn ngẫu nhiên $1$ người. Tính xác suất người đó bị nhiễm bệnh biết kết quả dương tính (làm tròn đến hàng phần mười) và nhận xét khẳng định của nhà sản xuất rằng dụng cụ đúng với hơn $90\%$ trường hợp dương tính.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig04.svg' | relative_url }}" alt="Sơ đồ Venn Thí dụ 2 Dạng 2 — Kiểm định sốt xuất huyết">
</figure>

Tổng số người dương tính là $1140 + 525 = 1665$. Xác suất cần tìm là $P = \dfrac{1140}{1665} \approx 0{,}7 = 70\% < 90\%$. Vậy khẳng định của nhà sản xuất là không đúng.

**Thí dụ 3.** *Một túi có $10$ hộp sữa chua dâu và $20$ hộp sữa chua nha đam; trong đó có $18$ hộp không đường ($7$ dâu, $11$ nha đam). Lấy ngẫu nhiên $1$ hộp. Tính xác suất để lấy được:*

1) *Hộp dâu, biết không đường.*
2) *Hộp nha đam, biết không đường.*
3) *Hộp dâu, biết có đường.*
4) *Hộp có đường, biết là nha đam.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig05.svg' | relative_url }}" alt="Sơ đồ Venn Thí dụ 3 Dạng 2 — Sữa chua dâu và nha đam">
</figure>

1) $P_1 = \dfrac{7}{18}$.
2) $P_2 = \dfrac{11}{18}$.
3) Số hộp có đường là $30 - 18 = 12$, trong đó có $10 - 7 = 3$ hộp dâu. Suy ra $P_3 = \dfrac{3}{12} = \dfrac{1}{4}$. *(Bản in ghi nhầm mẫu $18$ thành $3/18 = 1/6$).*
4) Số hộp nha đam có đường là $20 - 11 = 9$. Suy ra $P_4 = \dfrac{9}{20}$.

### Dạng 3. Sử dụng sơ đồ cây tính xác suất

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig06.svg' | relative_url }}" alt="Sơ đồ cây tổng quát cho hai giai đoạn A và B">
</figure>

- $P(AB) = P(A) \cdot P(B \mid A)$ theo nhánh $O\text{–}A\text{–}B$.
- $P(B) = P(A)P(B \mid A) + P(\overline{A})P(B \mid \overline{A})$.
- $P(\overline{B}) = P(A)P(\overline{B} \mid A) + P(\overline{A})P(\overline{B} \mid \overline{A})$.
- Công thức Bayes $P(A \mid B)$ bằng tỉ số xác suất nhánh $O\text{–}A\text{–}B$ trên tổng hai nhánh dẫn đến $B$.

**Thí dụ 1.** *Một con kiến bò theo cạnh lưới ô vuông từ điểm $A$. Nếu vừa bò ngang thì đến mắt lưới tiếp theo xác suất chuyển sang bò thẳng đứng là $0{,}4$; nếu vừa bò thẳng đứng thì xác suất chuyển sang bò ngang là $0{,}7$. Giả sử từ $A$ kiến bò ngang. Tính xác suất để đến mắt lưới thứ $3$ kiến bò theo phương thẳng đứng.*

**Lời giải.** Kí hiệu $A$ là biến cố tại mắt lưới thứ $2$ kiến bò thẳng đứng, $B$ là biến cố tại mắt lưới thứ $3$ kiến bò thẳng đứng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig07.svg' | relative_url }}" alt="Sơ đồ cây Thí dụ 1 Dạng 3 — Con kiến bò trên lưới ô vuông">
</figure>

Hai nhánh dẫn đến $B$ là $O\text{–}A\text{–}B$ và $O\text{–}\overline{A}\text{–}B$, suy ra $P(B) = 0{,}4 \cdot 0{,}3 + 0{,}6 \cdot 0{,}4 = 0{,}36$.

**Thí dụ 2.** *Một xưởng nhập nguyên liệu từ $3$ cơ sở $A, B, C$ theo tỉ lệ $25\%, 35\%, 40\%$; tỉ lệ hỏng tương ứng là $5\%, 4\%, 2\%$. Chọn ngẫu nhiên một nguyên liệu, tính xác suất các biến cố $M$: "của cơ sở $C$, biết không bị hỏng" và $N$: "bị hỏng, biết thuộc cơ sở $A$ hoặc $C$".*

**Lời giải.** Gọi $A, B, C$ là biến cố nguyên liệu thuộc các cơ sở tương ứng và $H$ là biến cố nguyên liệu bị hỏng. Ta có $P(A) = 0{,}25$, $P(H \mid A) = 0{,}05$; $P(B) = 0{,}35$, $P(H \mid B) = 0{,}04$; $P(C) = 0{,}4$, $P(H \mid C) = 0{,}02$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/figures/art05-fig08.svg' | relative_url }}" alt="Sơ đồ cây Thí dụ 2 Dạng 3 — Ba cơ sở nguyên liệu A, B, C">
</figure>

Từ sơ đồ cây: $P(\overline{H}) = 0{,}2375 + 0{,}336 + 0{,}392 = 0{,}9655$.

- $P(M) = P(C \mid \overline{H}) = \dfrac{P(C\overline{H})}{P(\overline{H})} = \dfrac{0{,}392}{0{,}9655} = \dfrac{392}{9655}$. *(Chính xác là $3920/9655 = 784/1931$).*
- $N = H \mid (A \cup C) = H \mid \overline{B}$. Ta có $P(\overline{B} \mid H) = 1 - \dfrac{P(BH)}{P(H)} = 1 - \dfrac{0{,}014}{1 - 0{,}9655} = \dfrac{41}{69}$. Suy ra:

$$P(N) = P(H \mid \overline{B}) = \frac{P(\overline{B} \mid H) \cdot P(H)}{P(\overline{B})} = \frac{\frac{41}{69}(1 - 0{,}9655)}{0{,}65} = \frac{41}{1300}.$$

**Thí dụ 3.** *Hộp I có $5$ bi trắng và $7$ bi đỏ; hộp II có $10$ bi trắng và $15$ bi đỏ. Lấy ngẫu nhiên $2$ bi từ hộp I bỏ sang hộp II, rồi lấy ngẫu nhiên $1$ bi từ hộp II. Tính xác suất viên bi lấy ra từ hộp II là bi chuyển từ hộp I sang, biết nó có màu trắng.*

**Lời giải.** Gọi $A$ là biến cố bi lấy từ hộp II được chuyển từ hộp I sang; $B$ là biến cố bi lấy từ hộp II màu trắng. Ta tính $P(A \mid B)$.

Ta có $p_1 = \dfrac{C_5^2}{C_{12}^2} = \dfrac{5}{33}$, $p_2 = \dfrac{5 \cdot 7}{C_{12}^2} = \dfrac{35}{66}$, $p_3 = \dfrac{C_7^2}{C_{12}^2} = \dfrac{7}{22}$; $p_{11} = \dfrac{12}{27} = \dfrac{4}{9}$, $p_{21} = \dfrac{11}{27}$, $p_{31} = \dfrac{10}{27}$.

Suy ra $P(B) = p_1 p_{11} + p_2 p_{21} + p_3 p_{31} = \dfrac{65}{162}$ (1).

Với biến cố $AB$, xác suất lấy được $1$ bi trắng của hộp I ở $3$ nhánh lần lượt là $p_{13} = \dfrac{2}{27}$, $p_{23} = \dfrac{1}{27}$, $p_{33} = 0$. Do đó $P(AB) = p_1 p_{13} + p_2 p_{23} = \dfrac{5}{162}$ (2).

Từ (1) và (2) suy ra $P(A \mid B) = \dfrac{P(AB)}{P(B)} = \dfrac{1}{13}$.

### Dạng 4. Sử dụng bảng mô tả

| | Biến cố $A$ | Biến cố $B$ | Tổng |
|---|---:|---:|---:|
| **Biến cố $M$** | $x$ | $y$ | $x + y$ |
| **Biến cố $N$** | $m$ | $n$ | $m + n$ |
| **Tổng** | $x + m$ | $y + n$ | |

Khi $\{A, B\}$ xung khắc và $\{M, N\}$ xung khắc thì $P(A \mid M) = \dfrac{x}{x + y}$, $P(A \mid N) = \dfrac{m}{m + n}$, $P(M \mid A) = \dfrac{x}{x + m}$, $P(N \mid B) = \dfrac{n}{y + n}$.

**Thí dụ 1.** *Khảo sát $1000$ em bé ($500$ trai, $500$ gái) về sở thích sư tử hay voi:*

| | Sư tử | Voi | Tổng |
|---|---:|---:|---:|
| **Bé trai** | 390 | 110 | **500** |
| **Bé gái** | 175 | 325 | **500** |
| **Tổng** | **565** | **435** | **1000** |

a) Xác suất chọn được bé thích sư tử, biết là bé trai: $p_1 = \dfrac{390}{500} = \dfrac{39}{50}$.

b) Xác suất chọn được bé gái, biết bé thích voi: $p_2 = \dfrac{325}{435} = \dfrac{65}{87}$.

**Thí dụ 2.** *Trên giá có $10$ sách Khoa học và $15$ sách Nghệ thuật, trong đó có $9$ sách tiếng Anh ($3$ Khoa học, $6$ Nghệ thuật), còn lại tiếng Việt. Lấy ngẫu nhiên $1$ quyển.*

**Lời giải.** Số sách tiếng Việt là $16$ ($7$ Khoa học, $9$ Nghệ thuật):

| | Khoa học | Nghệ thuật | Tổng |
|---|---:|---:|---:|
| **Tiếng Anh** | 3 | 6 | **9** |
| **Tiếng Việt** | 7 | 9 | **16** |
| **Tổng** | **10** | **15** | **25** |

a) Xác suất sách tiếng Việt biết là sách Khoa học: $p_1 = \dfrac{7}{10}$.

b) Xác suất sách Nghệ thuật biết là sách tiếng Anh: $p_2 = \dfrac{6}{9} = \dfrac{2}{3}$.

**Thí dụ 3.** *Thống kê $577\,006$ tai nạn giao thông theo việc thắt dây an toàn:*

| | Tử vong | Sống sót | Tổng |
|---|---:|---:|---:|
| **Không thắt dây an toàn** | 1601 | 162527 | **164128** |
| **Có thắt dây an toàn** | 510 | 412368 | **412878** |
| **Tổng** | **2111** | **574895** | **577006** |

a) Xác suất tử vong khi không thắt dây an toàn: $p_1 = \dfrac{1601}{164128} \approx 0{,}00975$.

b) Xác suất tử vong khi có thắt dây an toàn: $p_2 = \dfrac{510}{412878} \approx 0{,}00124$.

Tỉ số $\dfrac{p_1}{p_2} \approx 7{,}86$, cho thấy không thắt dây an toàn có tỉ lệ tử vong cao gấp khoảng $7{,}86$ lần so với có thắt dây an toàn.

*(Kỳ sau đăng tiếp)*
