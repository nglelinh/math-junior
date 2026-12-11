---
layout: thtt_article
title: "Quá trình hình thành cơ sở của Giải tích toán học cổ điển"
slug: "07-qua-trinh-hinh-thanh-co-so-cua-giai-tich-toan-hoc-co-dien"
section: "Lịch sử toán học"
author: "Nguyễn Thùy Thanh (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 576
month: 6
year: 2025
magazine_pages: "29–34"
lang: vi
permalink: /thtt/576/07-qua-trinh-hinh-thanh-co-so-cua-giai-tich-toan-hoc-co-dien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-lichsutoanhoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

Giải tích toán học (GTTH) cổ điển là toàn bộ những phần toán học tương ứng với lĩnh vực mang tên gọi lịch sử *"Giải tích các vô cùng bé"*, liên kết phép tính vi phân (PTVP) và phép tính tích phân (PTTP). Trong khi các giáo trình hiện đại thường trình bày PTVP trước rồi mới đến PTTP, tiến trình phát triển lịch sử lại diễn ra theo thứ tự ngược lại.

### I. CON ĐƯỜNG ĐẾN PHÉP TÍNH TÍCH PHÂN

#### $1^\circ$. Định nghĩa hình học: Tích phân xem như diện tích

Tiền sử của PTTP bắt nguồn từ bài toán tính diện tích và thể tích thời cổ đại. Xét hình thang cong:
$$D = \{(x; y) : a \le x \le b,\; 0 \le y \le f(x)\},$$
với $y = f(x)$ liên tục trên $[a; b]$. Theo phương pháp vét cạn của Archimedes, ta xấp xỉ $D$ bằng các hình bậc thang nội tiếp (tổng diện tích $S_*$) và ngoại tiếp (tổng diện tích $S^*$) thỏa mãn $S_* < S(D) < S^*$. Khi tăng số phần tử sơ cấp và thu nhỏ kích thước của chúng, $S^*$ đơn điệu giảm, $S_*$ đơn điệu tăng và hiệu $S^* - S_*$ bé tùy ý; giới hạn chung $S$ chính là diện tích $S(D)$ — điều mà sau này G. Leibniz gọi là tích phân xác định từ $a$ đến $b$ của hàm $f(x)$.

Trong tác phẩm *"Phỏng nón và phỏng cầu"*, Archimedes đã đạt được những kết quả tương đương với:
$$\int_0^a x\,dx = \frac{a^2}{2}; \qquad \int_0^a x^2\,dx = \frac{a^3}{3}; \qquad \int_0^a (x^2 + bx)\,dx = \int_0^a x^2\,dx + b\int_0^a x\,dx = \frac{a^3}{3} + \frac{ba^2}{2}.$$

**Ví dụ minh họa phương pháp Archimedes.** *Tính tích phân $\displaystyle\int_{-1}^{4}(1 + x)\,dx$.*

Hình thang cong tương ứng là tam giác vuông cân cạnh bằng $5$, có diện tích $\dfrac{25}{2}$. Phân hoạch đoạn $[-1; 4]$ thành $n$ đoạn con bằng nhau có độ dài $\dfrac{5}{n}$:
$$\Delta x_j = [x_{j-1}; x_j] = \left[-1 + \frac{5(j-1)}{n};\; -1 + \frac{5j}{n}\right], \quad j = \overline{1, n}.$$
Do $f(x) = 1 + x$ đồng biến nên $m_j = f(x_{j-1}) = \dfrac{5(j-1)}{n}$ và $M_j = f(x_j) = \dfrac{5j}{n}$. Do đó:
$$S_*(n) = \sum_{j=1}^n m_j \Delta x_j = \frac{25}{n^2}\sum_{j=1}^n (j - 1); \qquad S^*(n) = \sum_{j=1}^n M_j \Delta x_j = \frac{25}{n^2}\sum_{j=1}^n j.$$
Giới hạn chung của $S_*(n)$ và $S^*(n)$ là $\dfrac{25}{2}$, và $S^*(n) - S_*(n) = \dfrac{25}{n^2}\cdot n = \dfrac{25}{n}$ bé tùy ý khi $n$ đủ lớn. Vậy $\displaystyle\int_{-1}^{4}(1 + x)\,dx = \frac{25}{2}$.

Trong lịch sử tiếp theo:
- Thế kỷ XI, Alhazen (965–1039) dùng phương pháp vét cạn tính được kết quả tương đương $\displaystyle\int_0^a x^4\,dx$; trước đó nhà toán học ở Baghdad là Ibn-Korra đã giải bài toán cầu phương tương đương $\displaystyle\int_0^a \sqrt{x}\,dx$.
- Thế kỷ XVII, B. Cavalieri (1598–1647) chứng minh $\displaystyle\int_0^a x^n\,dx = \frac{a^{n+1}}{n+1}$ với $n = 1, 2, \dots, 9$ bằng hình học (1635, 1647), còn P. Fermat khái quát cho mọi số nguyên dương và cả lũy thừa hữu tỉ $\displaystyle\int_0^a x^{\frac{m}{n}}\,dx$.

#### $2^\circ$. Định nghĩa giải tích: Tích phân xem như giới hạn

Phân hoạch đoạn $[a; b]$ bởi các điểm $a = x_0 < x_1 < \dots < x_n = b$, chọn $\alpha_j \in [x_{j-1}; x_j]$ và lập tổng tích phân:
$$S_n = \sum_{j=1}^n f(\alpha_j)\Delta x_j, \quad \Delta x_j = x_j - x_{j-1} \quad (1).$$
Nếu khi $n \to \infty$ và $\lambda = \max|x_j - x_{j-1}| \to 0$, $S_n$ có giới hạn $S$ không phụ thuộc vào phép phân hoạch và cách chọn $\alpha_j$, thì $S$ là tích phân xác định của $f(x)$ từ $a$ đến $b$:
$$\int_a^b f(x)\,dx = \lim_{\substack{\lambda \to 0 \\ n \to \infty}} \sum_{j=1}^n f(\alpha_j)\Delta x_j \quad (2).$$
Mọi hàm liên tục trên $[a; b]$ đều khả tích trên đoạn đó. Cơ sở thật sự của định nghĩa tích phân là khái niệm giới hạn — chỉ được xây dựng chặt chẽ vào đầu thế kỷ XIX bởi A. Cauchy và phát biểu dưới dạng $(2)$ vào giữa thế kỷ XIX bởi B. Riemann.

#### $3^\circ$. Một số công trình đã công bố về PTTP của G. Leibniz

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/photo-07-leibniz.webp' | relative_url }}" alt="Chân dung nhà toán học G. Leibniz (1646–1716)">
  <figcaption>G. Leibniz (1646–1716)</figcaption>
</figure>

Năm 1686, hai năm sau ấn phẩm đầu tiên về PTVP (1684), G. Leibniz công bố bài báo *"Về hình học sâu sắc..."* trên tạp chí *Acta Eruditorum*, trình bày các quy tắc của PTTP và đưa vào ký hiệu $\displaystyle\int f(x)\,dx$ (dấu "$\int$" là chữ "S" kéo dài từ chữ Latinh *Summa*, và ông nhấn mạnh không bỏ thừa số $dx$). Ký hiệu tích phân có cận $\displaystyle\int_a^b$ được J. Fourier (1768–1830) đề xuất khoảng năm 1819–1822.

Trong bài báo năm 1686, Leibniz viết: *"Vì $d\dfrac{y^2}{2} = y\,dy$ nên $\displaystyle\int y\,dy = \frac{y^2}{2}$"*, qua đó xác lập mối quan hệ ngược nhau giữa PTVP và PTTP (dấu "$\int$" và "$d$" ngược nhau như lũy thừa và khai căn).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/photo-07-barrow.webp' | relative_url }}" alt="Chân dung nhà toán học Anh Isaac Barrow (1630–1677)">
  <figcaption>Isaac Barrow (1630–1677)</figcaption>
</figure>

Trước đó năm 1670, nhà toán học Anh Isaac Barrow (1630–1677) cũng phát hiện tính ngược nhau này bằng hình học trong *"Các bài giảng về hình học, Bài giảng X"*. Tiếp đó, trong các công trình năm 1693 và 1694, Leibniz giải thích việc tìm tích phân của $f(x)$ quy về tìm hàm $F(x)$ có độ dốc $F'(x) = f(x)$ và đưa vào hằng số cộng tùy ý (hằng số tích phân).

### II. CON ĐƯỜNG ĐẾN PHÉP TÍNH VI PHÂN

#### $1^\circ$. Đạo hàm xem như độ dốc

Bài toán dựng tiếp tuyến tại điểm bất kỳ $M_0 = (x_0, y_0)$ của đường cong $y = f(x)$ là mối quan tâm lớn của thế kỷ XV–XVII. Lấy điểm $M = (x, y)$ gần $M_0$, cát tuyến $M_0 M$ lập với chiều dương trục $Ox$ góc $\varphi$ có hệ số góc $\tan\varphi = \dfrac{\Delta y}{\Delta x}$ (với $\Delta x = x - x_0,\; \Delta y = y - y_0$). Khi $M \to M_0$ ($\Delta x \to 0$), vị trí giới hạn của cát tuyến là tiếp tuyến tại $M_0$ lập góc $\alpha$ với $Ox$, và $\dfrac{\Delta y}{\Delta x}$ dần đến $\tan\alpha$ — độ dốc của tiếp tuyến.

Năm 1669, I. Barrow rời bỏ toán học sang thần học và trao lại cương vị lãnh đạo Bộ môn toán cùng toàn bộ kết quả nghiên cứu cho người học trò xuất sắc của mình là Isaac Newton.

#### $2^\circ$. Đạo hàm xem như giới hạn

Năm 1638, P. Fermat đề xuất phương pháp tìm cực trị bằng cách biến đổi $\dfrac{f(x+h) - f(x)}{h}$ theo lũy thừa của $h$, bỏ các số hạng chứa $h$ (tương đương cho $h \to 0$) rồi cho bằng $0$. Ngày nay phép toán đó tương đương với tính giới hạn:
$$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h} \quad (1)$$
và điều kiện cần để hàm khả vi đạt cực trị được gọi là *Định lý Fermat*. Thuật ngữ *"đạo hàm"* (*dérivée*) xuất hiện lần đầu trong sách của L. Arbogast (1800), sau đó được Lagrange gắn với ký hiệu $y',\; f'(x)$, còn Cauchy dùng $Df(x)$.

#### $3^\circ$. G. Leibniz với PTVP

Khái niệm cơ sở của Leibniz là *vi phân*: số gia $x - x_0$ ký hiệu là $dx$ (*differentia*), số gia $y - y_0$ ký hiệu là $dy$, từ đó có ký hiệu $\dfrac{dy}{dx}$; đến giữa thế kỷ XVIII L. Euler viết $\dfrac{dy}{dx} = \lim_{\Delta x \to 0}\dfrac{\Delta y}{\Delta x}$. Tháng 5/1684, Leibniz công bố bài báo 6 trang *"Phương pháp mới về cực đại và cực tiểu..."* trên *Acta Eruditorum*, nêu rõ quy tắc tính vi phân và khảo sát cực trị — nhiều nhà sử học xem năm 1684 là năm sinh của Phép tính vi phân. Chính ông và học trò J. Bernoulli đã đặt tên hai thuật ngữ PTVP và PTTP.

Từ hệ thức vi phân $dy = y'\Delta x = f'(x)\,dx$ (vì $dx = \Delta x$), ta có $\dfrac{dy}{dx} = f'(x)$ và lập được bảng đạo hàm – vi phân các hàm sơ cấp cơ bản.

#### $4^\circ$. Ví dụ: Xét hàm $y = |x|$

- **(i)** $y = |x|$ liên tục với mọi $x$ vì $|\Delta y| = \bigl||x + \Delta x| - |x|\bigr| \le |\Delta x| \to 0$ khi $\Delta x \to 0$.
- **(ii)** Với $x > 0$ (và $\Delta x$ đủ bé để $x + \Delta x > 0$), $\dfrac{\Delta y}{\Delta x} = \dfrac{x + \Delta x - x}{\Delta x} = 1$; với $x < 0$, $\dfrac{\Delta y}{\Delta x} = \dfrac{-(x + \Delta x) - (-x)}{\Delta x} = -1$. Do đó:
$$(|x|)' = \lim_{\Delta x \to 0}\frac{\Delta y}{\Delta x} = \begin{cases} 1 & \text{khi } x > 0 \\ -1 & \text{khi } x < 0. \end{cases}$$
- Tại $x = 0$: $\dfrac{\Delta y}{\Delta x} = \dfrac{|\Delta x|}{\Delta x}$, nên giới hạn bên phải là $\displaystyle\lim_{\Delta x \to 0^+}\frac{\Delta y}{\Delta x} = 1$ và giới hạn bên trái là $\displaystyle\lim_{\Delta x \to 0^-}\frac{\Delta y}{\Delta x} = -1$. Vậy hàm $y = |x|$ không có đạo hàm tại $x = 0$.

Ví dụ này cho thấy tồn tại hàm liên tục nhưng không khả vi tại một điểm. Đến năm 1875, K. Weierstrass còn xây dựng được hàm liên tục khắp nơi nhưng không có đạo hàm tại bất kỳ điểm nào, thúc đẩy yêu cầu chặt chẽ hóa cơ sở giải tích.

### III. TÍNH TÍCH PHÂN THEO NGUYÊN HÀM. ĐỊNH LÝ CƠ BẢN CỦA GIẢI TÍCH

#### $1^\circ$. Khái quát về nguyên hàm

Hàm $F(x)$ gọi là *nguyên hàm* (thuật ngữ *primitivus* do Lagrange đưa ra năm 1797) của $f(x)$ trên một khoảng (hay đoạn) nếu $F'(x) = f(x)$, hay $dF(x) = f(x)\,dx$. Nguyên hàm không duy nhất mà lập thành họ $F(x) + C$ ($C$ là hằng số tùy ý), ký hiệu $\displaystyle\int f(x)\,dx = F(x) + C$.

Các tính chất cơ bản của nguyên hàm:
- **i)** $\dfrac{d}{dx}\left[\displaystyle\int f(x)\,dx\right] = f(x)$ hay $d\displaystyle\int f(x)\,dx = f(x)\,dx$.
- **ii)** $\displaystyle\int F'(x)\,dx = F(x) + C$ hay $\displaystyle\int dF(x) = F(x) + C$.

Đọc bảng vi phân từ phải sang trái ta thu được bảng tích phân các hàm sơ cấp cơ bản, chẳng hạn:
$$d(x^3) = 3x^2\,dx \implies \int 3x^2\,dx = x^3 + C; \qquad d(\tan x) = \frac{dx}{\cos^2 x} \implies \int \frac{dx}{\cos^2 x} = \tan x + C;$$
$$d\left(\frac{a^x}{\ln a}\right) = a^x\,dx \implies \int a^x\,dx = \frac{a^x}{\ln a} + C \quad (a > 0,\; a \ne 1).$$

#### $2^\circ$. Định lý cơ bản của Giải tích

Giả sử $f(x)$ liên tục trên $[a; b]$. Xét hàm tích phân với cận trên biến thiên $x \in [a; b]$:
$$F(x) = \int_a^x f(t)\,dt \quad (1),$$
trong đó $F(a) = \displaystyle\int_a^a f(t)\,dt = 0$. **Định lý cơ bản của Giải tích** khẳng định:
$$\frac{d}{dx}\left(\int_a^x f(t)\,dt\right) = f(x) \quad (2).$$
Suy ra mọi hàm liên tục đều có nguyên hàm và $F(x) = \displaystyle\int_a^x f(t)\,dt$ là một trong các nguyên hàm của nó.

#### $3^\circ$. Công thức cơ bản của PTTP (Công thức Newton – Leibniz)

Giả sử $G(x)$ là một nguyên hàm bất kỳ của $f(x)$ trên $[a; b]$. Khi đó $F(x) = \displaystyle\int_a^x f(t)\,dt = G(x) + C$. Từ $F(a) = 0 \implies C = -G(a)$, suy ra $F(x) = G(x) - G(a)$. Thay $x = b$ ta thu được **công thức Newton – Leibniz**:
$$\int_a^b f(t)\,dt = G(b) - G(a) \quad (3),$$
hay viết hình thức là $\displaystyle\int_a^b f(x)\,dx = \left.\int f(x)\,dx\right|_a^b$. Kết quả này hoàn toàn không phụ thuộc vào việc chọn nguyên hàm $G(x)$.

**Ví dụ:**
1. $\displaystyle\int_2^4 x^2\,dx = \left.\frac{x^3}{3}\right|_2^4 = \frac{64}{3} - \frac{8}{3} = 18\frac{2}{3}$.
2. $\displaystyle\int_1^2 2^x\,dx = \left.\frac{2^x}{\ln 2}\right|_1^2 = \frac{2}{\ln 2}$.

Việc tính tích phân thông qua nguyên hàm (bỏ qua phép lấy tổng và chuyển qua giới hạn trực tiếp) là bước ngoặt vĩ đại do Newton và Leibniz tạo nên, mở đường cho sự phát triển rực rỡ của Giải tích toán học cổ điển.
