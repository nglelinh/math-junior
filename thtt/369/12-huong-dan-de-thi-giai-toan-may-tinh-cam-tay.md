---
layout: thtt_article
title: "Hướng dẫn nội dung và cấu trúc đề thi học sinh giỏi giải toán trên máy tính cầm tay các môn Vật lí, Hóa học và Sinh học (Tiếp theo kì trước)"
slug: "12-huong-dan-de-thi-giai-toan-may-tinh-cam-tay"
section: "Kì thi khu vực lần thứ 8 giải toán trên máy tính cầm tay"
author: "Thế Thạch – Vĩnh Linh"
issue: 369
month: "03"
year: 2008
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/369/12-huong-dan-de-thi-giai-toan-may-tinh-cam-tay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-maytinh.webp' | relative_url }}" alt="Hướng dẫn nội dung và cấu trúc đề thi HSG giải toán trên máy tính cầm tay">
</figure>

## 4. VÍ DỤ ĐỀ BÀI TOÁN VÀ CÁCH GIẢI

### MÔN VẬT LÍ

**Bài 1. Chu kì dao động của con lắc đơn.**
Tại một nơi trên Trái Đất, một con lắc đơn khi có chiều dài $l_1$ thì dao động với chu kì $T_1$; có chiều dài $l_2$ thì dao động với chu kì $T_2$. Biết rằng, con lắc đơn khi có chiều dài $(l_1 + l_2)$ thì dao động với chu kì $T = 2{,}7\text{ s}$; có chiều dài $(l_1 - l_2)$ thì dao động với chu kì là $T' = 0{,}8\text{ s}$. Hãy tính chu kì dao động $T_1$ và $T_2$ của con lắc đơn khi có chiều dài tương ứng là $l_1$ và $l_2$.

**Cách giải.** Biểu thức của các chu kì:

$$T_1 = 2\pi\sqrt{\frac{l_1}{g}}; \quad T_2 = 2\pi\sqrt{\frac{l_2}{g}}; \quad T = 2\pi\sqrt{\frac{l_1 + l_2}{g}}; \quad T' = 2\pi\sqrt{\frac{l_1 - l_2}{g}}.$$

Suy ra $\dfrac{l_1}{T_1^2} = \dfrac{l_2}{T_2^2} = \dfrac{l_1 + l_2}{T^2} = \dfrac{l_1 - l_2}{T'^2}$. Vậy $T_1^2 + T_2^2 = T^2$ và $T_1^2 - T_2^2 = T'^2$.

Do đó

$$T_1 = \sqrt{\frac{T^2 + T'^2}{2}} = \sqrt{\frac{2{,}7^2 + 0{,}8^2}{2}} \approx 1{,}9912\text{ s}; \qquad T_2 = \sqrt{\frac{T^2 - T'^2}{2}} = \sqrt{\frac{2{,}7^2 - 0{,}8^2}{2}} \approx 1{,}8235\text{ s}.$$

**Bài 2. Thông số của ống dây.**
Một ống dây dẫn có điện trở $R$ và hệ số tự cảm $L$. Đặt vào hai đầu ống một hiệu điện thế một chiều $12\text{ V}$ thì cường độ dòng điện trong ống là $0{,}2435\text{ A}$. Đặt vào hai đầu ống một hiệu điện thế xoay chiều tần số $50\text{ Hz}$ có giá trị hiệu dụng $100\text{ V}$ thì cường độ hiệu dụng của dòng điện trong ống dây là $1{,}1204\text{ A}$. Tính $R, L$.

**Cách giải.**
- Mắc ống dây vào hiệu điện thế một chiều, ta có $U_1 = R I_1 \Rightarrow R = \dfrac{U_1}{I_1} = \dfrac{12}{0{,}2435} \approx 49{,}2813\,\Omega$.
- Mắc ống dây vào hiệu điện thế xoay chiều, ta có $U_2 = Z I_2 \Rightarrow Z = \dfrac{U_2}{I_2}$; $Z_L^2 = Z^2 - R^2 \Rightarrow \omega^2 L^2 = \dfrac{U_2^2}{I_2^2} - \dfrac{U_1^2}{I_1^2}$.

Suy ra

$$L = \sqrt{\frac{\dfrac{U_2^2}{I_2^2} - \dfrac{U_1^2}{I_1^2}}{4\pi^2 f^2}} = \sqrt{\frac{\dfrac{100^2}{1{,}1204^2} - \dfrac{12^2}{0{,}2435^2}}{4\pi^2 \cdot 50^2}} \approx 5{,}8445\text{ H}.$$

### MÔN HÓA HỌC

**Bài 1.** Hai nguyên tố hóa học $X$ và $Y$ ở điều kiện thường đều là chất rắn. Số mol của $X$ có trong $8{,}4\text{ gam}$ $X$ nhiều hơn so với số mol của $Y$ có trong $6{,}4\text{ gam}$ $Y$ là $0{,}15\text{ mol}$. Biết khối lượng mol nguyên tử của $X$ nhỏ hơn khối lượng mol nguyên tử của $Y$ là $8\text{ gam}$. Xác định kí hiệu hóa học của $X$ và $Y$.

- **Phần thứ nhất (lời giải hóa học):** Kí hiệu khối lượng mol nguyên tử của $X$ và $Y$ thứ tự là $x$ và $y$. Ta có $n_X = \dfrac{8{,}4}{x}$; $n_Y = \dfrac{6{,}4}{y}$ nên $\dfrac{8{,}4}{x} - \dfrac{6{,}4}{y} = 0{,}15$. Theo giả thiết $x + 8 = y$, từ đó suy ra $0{,}15x^2 - 0{,}8x - 67{,}2 = 0$.
- **Phần thứ hai (sử dụng máy tính bỏ túi):** Giải phương trình bậc hai (`MODE` → `EQN` → `Degree 2`) với $a = 0{,}15$, $b = -0{,}8$, $c = -67{,}2$, thu được $x_1 = 24$, $x_2 = -18{,}6666\ldots$
- **Phần thứ ba (kết quả):** Vì $x > 0$ nên chọn $x = 24 \Rightarrow X$ là $\text{Mg}$; $y = 24 + 8 = 32 \Rightarrow Y$ là $\text{S}$.

**Bài 2.** Hòa tan $15{,}8\text{ gam}$ hỗn hợp $A$ gồm $\text{Na}_2\text{CO}_3$, $\text{K}_2\text{CO}_3$ và $\text{Na}_2\text{O}$ bằng dung dịch $\text{HCl}$ thoát ra $1{,}68\text{ lít}$ $\text{CO}_2$ (đktc) và thu được dung dịch $B$. Cô cạn dung dịch $B$ được $22{,}025\text{ gam}$ hỗn hợp chứa hai muối khan. Tính thành phần $\%$ hỗn hợp $A$.

- **Phần thứ nhất (lời giải hóa học):** Các phương trình hóa học:

$$\text{Na}_2\text{O} + 2\text{HCl} \to 2\text{NaCl} + \text{H}_2\text{O}$$

$$\text{Na}_2\text{CO}_3 + 2\text{HCl} \to 2\text{NaCl} + \text{CO}_2\uparrow + \text{H}_2\text{O}$$

$$\text{K}_2\text{CO}_3 + 2\text{HCl} \to 2\text{KCl} + \text{CO}_2\uparrow + \text{H}_2\text{O}.$$

Hỗn hợp hai muối khan là $\text{NaCl}$ và $\text{KCl}$. Số mol khí thoát ra là $n_{\text{CO}_2} = \dfrac{1{,}68}{22{,}4} = 0{,}075\text{ mol}$. Đặt số mol $\text{Na}_2\text{O}, \text{Na}_2\text{CO}_3, \text{K}_2\text{CO}_3$ lần lượt là $x, y, z$, ta có hệ phương trình:

$$\begin{cases} 62x + 106y + 138z = 15{,}8 \\ 117x + 117y + 149z = 22{,}025 \\ y + z = 0{,}075. \end{cases}$$

- **Phần thứ hai (máy tính bỏ túi):** Giải hệ phương trình $3$ ẩn (`EQN` → `Unknowns 3`), thu được $x \approx 0{,}0982$, $y \approx 0{,}0199$, $z \approx 0{,}0551$.
- **Phần thứ ba (kết quả):**
  - $\%$ khối lượng $\text{Na}_2\text{O} = 38{,}53\%$;
  - $\%$ khối lượng $\text{Na}_2\text{CO}_3 = 13{,}35\%$;
  - $\%$ khối lượng $\text{K}_2\text{CO}_3 = 48{,}12\%$.

### MÔN SINH HỌC

**Bài 1.** Ở một loài thực vật, nếu các gen trên một NST đều liên kết hoàn toàn thì khi tự thụ phấn nó có khả năng tạo nên $1024$ kiểu tổ hợp giao tử. Trong một thí nghiệm người ta thu được một số hợp tử. Cho $\dfrac{1}{4}$ số hợp tử phân chia $3$ lần liên tiếp, $\dfrac{2}{3}$ số hợp tử phân chia $2$ lần liên tiếp, còn bao nhiêu chỉ qua phân chia $1$ lần. Sau khi phân chia số NST tổng cộng của tất cả các hợp tử là $580$. Hỏi số noãn được thụ tinh?

**Cách giải.** Vì là thực vật tự thụ phấn nên có số kiểu giao tử là $\sqrt{1024} = 32 = 2^5$. Suy ra số NST trong bộ NST $2n$ là $10$. Gọi $x$ là số hợp tử thu được trong thí nghiệm ($x$ cũng là số noãn được thụ tinh), ta có phương trình

$$\frac{1}{4}x \cdot 2^3 + \frac{2}{3}x \cdot 2^2 + \left[x - \left(\frac{x}{4} + \frac{2x}{3}\right)\right] \cdot 2 = \frac{580}{10} \Rightarrow \frac{29}{6}x = 58 \Rightarrow x = 12.$$

**Kết quả:** $x = 12$.

**Bài 2.** Lai $2$ cá thể đều dị hợp từ $2$ cặp gen, mỗi gen trên $1$ NST thường. Tại vùng sinh sản trong cơ quan sinh dục của cá thể đực có $4$ tế bào $A, B, C, D$ phân chia liên tiếp nhiều đợt để hình thành các tế bào sinh dục sơ khai, sau đó tất cả đều qua vùng sinh trưởng và tới vùng chín để hình thành giao tử. Số giao tử có nguồn gốc từ tế bào $A$ sinh ra bằng tích số của các tế bào sinh dục sơ khai do tế bào $A$ và tế bào $B$ sinh ra. Số giao tử do các tế bào có nguồn gốc từ tế bào $C$ sinh ra gấp đôi số giao tử có nguồn gốc từ tế bào $A$. Số giao tử do các tế bào có nguồn gốc từ tế bào $D$ sinh ra đúng bằng số tế bào sinh dục sơ khai có nguồn gốc từ tế bào $A$. Tất cả các giao tử đều tham gia thụ tinh nhưng chỉ có $80\%$ đạt kết quả. Tính ra mỗi kiểu tổ hợp giao tử đã thu được $6$ hợp tử. Nếu thời gian phân chia tại vùng sinh sản của các tế bào $A, B, C, D$ bằng nhau thì tốc độ phân chia của tế bào nào nhanh hơn và nhanh hơn bao nhiêu lần?

**Cách giải.** Hai cá thể đều dị hợp tử $2$ cặp gen, mỗi gen trên $1$ NST thường do đó các cặp gen phân li độc lập, vậy số kiểu tổ hợp giao tử là $2^2 \cdot 2^2 = 16$ (kiểu). Số hợp tử thu được là $16 \cdot 6 = 96$ (hợp tử). Vì hiệu quả thụ tinh là $80\%$ nên số giao tử được hình thành là $96 : 80\% = 120$ (giao tử). Suy ra số tế bào sinh dục sơ khai đực tham gia giảm phân là $120 : 4 = 30$.

Gọi $x, y, z, t$ lần lượt là số tế bào sinh dục sơ khai có nguồn gốc từ các tế bào $A, B, C, D$. Ta có hệ phương trình

$$\begin{cases} x + y + z + t = 30 \\ xy = 4x \\ z = 2x \\ 4t = x \end{cases} \Leftrightarrow \begin{cases} x = 8 \\ y = 4 \\ z = 16 \\ t = 2. \end{cases}$$

Số lần phân bào tính theo công thức $2^k$ ($k$ là số lần phân bào), ta có $k_A = 3$, $k_B = 2$, $k_C = 4$, $k_D = 1$.

**Kết quả:** Tỉ lệ tốc độ phân bào của các tế bào $A, B, C, D$ là $V_A : V_B : V_C : V_D = 3 : 2 : 4 : 1$.
