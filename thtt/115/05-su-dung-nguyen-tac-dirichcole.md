---
layout: thtt_article
title: "Sử dụng nguyên tắc Đirichcơlê"
slug: "05-su-dung-nguyen-tac-dirichcole"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Vũ Tiến Việt"
issue: 115
month: "9"
year: 1980
magazine_pages: "12–14"
lang: vi
permalink: /thtt/115/05-su-dung-nguyen-tac-dirichcole/
---

Trong Báo *Toán học và tuổi trẻ* số 71 có bài: «Nguyên tắc Đirichcơlê – những chiếc lồng và các chú thỏ». Dạng đơn giản nhất của nó được phát biểu là: «Không thể nhốt $7$ chú thỏ vào $3$ chiếc lồng sao cho mỗi lồng không có quá $2$ con». Trong bài báo nhỏ này, tôi muốn giới thiệu với các bạn một vài bài toán khác, sử dụng nguyên tắc Đirichcơlê khá thú vị và độc đáo.

**Bài toán 1.** *Một khu rừng lim có dạng hình vuông, mỗi chiều $1\text{ km}$. Trong rừng có $4500$ cây lim, cây to nhất có đường kính $0{,}5\text{ m}$. Chứng minh rằng trong khu rừng ấy có ít nhất $60$ mảnh đất, diện tích mỗi mảnh $200\text{ m}^2$, không có một cây lim nào.*

**Giải.** Ta hãy chia khu rừng theo cách sau:

Trên một cạnh của hình vuông đặt $48$ đoạn mỗi đoạn dài $20\text{ m}$, khoảng cách giữa hai đoạn liên tiếp là $0{,}6\text{ m}$, mỗi đoạn ở hai đầu cách mép rừng $5{,}9\text{ m}$:

$$(48 \times 20\text{ m} + 47 \times 0{,}6\text{ m} + 2 \times 5{,}9\text{ m} = 1000\text{ m} = 1\text{ km}).$$

Trên cạnh tiếp theo đặt $95$ đoạn mỗi đoạn dài $10\text{ m}$, khoảng cách giữa hai đoạn liên tiếp là $0{,}52\text{ m}$, mỗi đoạn ở hai đầu cách mép rừng $0{,}56\text{ m}$:

$$(95 \times 10\text{ m} + 94 \times 0{,}52\text{ m} + 2 \times 0{,}56\text{ m} = 1000\text{ m} = 1\text{ km}).$$

Như vậy ta được $48 \times 95 = 4560$ mảnh đất hình chữ nhật kích thước $20\text{ m} \times 10\text{ m}$ (diện tích $200\text{ m}^2$), gọi đó là những «chiếc lồng». Những mảnh đất còn lại gọi là «đường ngăn» giữa các «lồng».

Bây giờ coi $4500$ cây lim là các «chú thỏ». Rõ ràng là không thể xảy ra trường hợp một «chú thỏ» nào đó có một phần ở «lồng» này và có một phần ở «lồng» khác, bởi vì «chú thỏ» to nhất có đường kính $0{,}5\text{ m}$ mà kích thước các «đường ngăn» đều lớn hơn $0{,}5\text{ m}$.

Do đó suy ra có ít nhất $4560 - 4500 = 60$ «chiếc lồng» không có một «chú thỏ» nào, đó là điều phải chứng minh.

**Bài toán 2.** *Chứng minh rằng tồn tại một số tự nhiên chia hết cho $1979$, mà $4$ chữ số tận cùng của nó là $1978$.*

**Giải.** Xét $1979$ số tự nhiên sau đây:

$$1978,\ 19781978,\ 197819781978,\ \dots,\ \underbrace{19781978\dots 19781978}_{1979 \text{ nhóm } 1978}.$$

Ta coi các số tự nhiên đó là các «chú thỏ».

Bây giờ ta xét $1979$ «chiếc lồng» như sau:

- «lồng» thứ nhất dùng để nhốt những «chú thỏ» chia cho $1979$ thì dư $1$,
- «lồng» thứ hai dùng để nhốt những «chú thỏ» chia cho $1979$ thì dư $2$,
- $\dots$
- «lồng» thứ $1978$ dùng để nhốt những «chú thỏ» chia cho $1979$ thì dư $1978$,
- «lồng» thứ $1979$ («lồng» cuối cùng) dùng để nhốt những «chú thỏ» nào chia hết cho $1979$ (dư là $0$).

Nếu không có một «chú thỏ» nào đó bị nhốt vào «lồng» cuối cùng, thì trong $1978$ «lồng» còn lại sẽ có một «lồng» mà ở đó nhốt ít nhất $2$ «chú thỏ». Giả sử $2$ «chú thỏ» đó là

$$\underbrace{19781978\dots 19781978}_{k \text{ nhóm } 1978} = t_1, \qquad \underbrace{19781978\dots 19781978}_{l \text{ nhóm } 1978} = t_2$$

với $1979 \ge k > l \ge 1$.

Khi đó $(t_1 - t_2)$ chia hết cho $1979$. Ta có

$$t_1 - t_2 = \underbrace{19781978\dots 1978}_{k - l \text{ nhóm } 1978}\underbrace{0000\dots 0000}_{4l \text{ chữ số } 0} = \underbrace{19781978\dots 1978}_{k - l \text{ nhóm } 1978} \times 10^{4l}$$

thế mà $10^{4l}$ và $1979$ là nguyên tố cùng nhau. Bởi vậy, $\underbrace{19781978\dots 1978}_{(k - l) \text{ nhóm } 1978}$ chia hết cho $1979$, đó là điều phải chứng minh.

**Bài toán 3.** *Chứng minh rằng từ $2^{n+1} - 1$ số nguyên bất kỳ, có thể chọn được $2^n$ số mà tổng của chúng chia hết cho $2^n$.*

**Giải.** Ta chứng minh bằng phương pháp quy nạp toán học. Trước hết chứng minh cho $n = 1$:

Lúc này ta có $3$ số nguyên bất kỳ, coi đó là $3$ «chú thỏ». Xét $2$ «chiếc lồng» như sau:

- «lồng» thứ nhất dùng để nhốt những «chú thỏ» chẵn.
- «lồng» thứ hai dùng để nhốt những «chú thỏ» lẻ.

Thế thì phải có $2$ «chú thỏ» nào đó bị nhốt trong cùng một «chiếc lồng» do đó tổng của chúng sẽ là số chẵn, tức là sẽ chia hết cho $2$.

Bây giờ giả sử bài toán đã đúng với $n = k$, ta chứng minh rằng nó đúng với $n = k + 1$:

Lúc này ta có $2^{k+2} - 1$ số nguyên bất kỳ, ta chia chúng thành $3$ nhóm: nhóm thứ nhất gồm $2^{k+1} - 1$ số, nhóm thứ hai gồm $2^{k+1} - 1$ số và nhóm thứ ba chỉ có $1$ số. Theo giả thiết quy nạp từ nhóm thứ nhất ta có thể chọn được $2^k$ số mà tổng của chúng chia hết cho $2^k$, gọi tổng này là $S_1$ và từ nhóm thứ hai ta có thể chọn được $2^k$ số mà tổng số của chúng chia hết cho $2^k$, gọi tổng này là $S_2$.

Thế là ta đã chọn ra $2^{k+1}$ số, còn lại là $2^{k+1} - 1$ số. Vẫn theo giả thiết quy nạp từ $2^{k+1} - 1$ số còn lại, ta lại có thể chọn được $2^k$ số mà tổng của chúng chia hết cho $2^k$, gọi tổng này là $S_3$.

Ta có: $S_1 = 2^k\cdot t_1$, $S_2 = 2^k\cdot t_2$ và $S_3 = 2^k\cdot t_3$, ở đây $t_1, t_2, t_3$ là $3$ số nguyên nào đó, coi là $3$ «chú thỏ». Thế thì phải có $2$ «chú thỏ» nào đó bị nhốt trong cùng một «chiếc lồng», không giảm tổng quát giả sử đó là $t_1, t_2$. Do đó $(t_1 + t_2)$ là số chẵn, tức $(t_1 + t_2) = 2l$ ($l$ nguyên). Suy ra $(S_1 + S_2) = 2^{k+1}\cdot l$, tức $(S_1 + S_2)$ chia hết cho $2^{k+1}$, thế mà $(S_1 + S_2)$ lại là tổng của $2^{k+1}$ số được chọn.

Bài toán đã được chứng minh xong.

**Bài toán 4.** *Trong hình vuông đơn vị có $101$ điểm phân bố tùy ý. Chứng minh rằng có ít nhất $5$ điểm, có thể nằm trong một hình tròn bán kính $\frac{1}{7}$.*

**Giải.** Ta chia hình vuông đơn vị thành $25$ hình vuông nhỏ bằng cách chia đều mỗi cạnh thành $5$ phần bằng nhau, gọi đó là $25$ «chiếc lồng», cạnh của mỗi «lồng» đều là $\frac{1}{5}$. Bây giờ coi $101$ điểm là $101$ «chú thỏ».

Thế thì phải có ít nhất $5$ «chú thỏ» nào đó bị nhốt trong cùng một «lồng», vì $101 > 25 \cdot 4 = 100$.

Đường tròn ngoại tiếp «chiếc lồng» đó bán kính là $\frac{1}{5\sqrt{2}}$, thế mà

$$\frac{1}{5\sqrt{2}} = \frac{1}{\sqrt{50}} < \frac{1}{\sqrt{49}} = \frac{1}{7}.$$

Vậy $5$ «chú thỏ» nói trên có thể nằm trong một hình tròn bán kính $\frac{1}{7}$.

---

Sau cùng, để kết thúc, mời các bạn thử giải hai bài toán sau đây bằng cách sử dụng nguyên tắc Đirichcơlê.

1) Chứng minh rằng nếu hai số nguyên $m$ và $n$ nguyên tố cùng nhau, thì tìm được số tự nhiên $k$ sao cho $m^k - 1$ chia hết cho $n$.

2) Cho $n + 1$ số tự nhiên khác nhau, nhỏ hơn $2n$. Chứng minh rằng có thể chọn ra $3$ số sao cho trong đó có một số bằng tổng của hai số kia.
