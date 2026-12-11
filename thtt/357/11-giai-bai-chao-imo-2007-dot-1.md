---
layout: thtt_article
title: "Giải bài Chào IMO 2007 – Đợt 1 (Bài I-1 đến I-5)"
slug: "11-giai-bai-chao-imo-2007-dot-1"
section: "Giải bài Chào IMO 2007"
author: "Việt Hải, Nguyễn Đăng Phất, Hồ Quang Vinh, Phạm Thị Bạch Ngọc, Nguyễn Khắc Minh"
issue: 357
month: "03"
year: 2007
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/357/11-giai-bai-chao-imo-2007-dot-1/
---

## Bài I-1

*Hãy tìm số tự nhiên nhỏ nhất không chia hết cho $11$ và có tính chất: Khi thay bất kì chữ số nào bởi một chữ số sai khác với chữ số đó $1$ đơn vị ta sẽ nhận được một số chia hết cho $11$.*

**Lời giải.** Gọi số phải tìm là $A = \overline{a_n a_{n-1} \dots a_1 a_0}$ gồm $n + 1$ chữ số với $a_n \neq 0$, $0 \le a_i \le 9$ với $i = 0, 1, \dots, n$.

1) Giả sử có chữ số $a_i$ nào đó ($0 \le i \le n$) mà $0 < a_i < 9$ thì khi thay $a_i$ trong $A$ bởi $a_i + 1$ được $A_1 = A + 10^i$ chia hết cho $11$, khi thay $a_i$ trong $A$ bởi $a_i - 1$ được $A_2 = A - 10^i$ chia hết cho $11$, suy ra $A_1 - A_2 = 2\cdot 10^i$ chia hết cho $11$, nhưng điều này không thể xảy ra. Vậy $a_i = 0$ hoặc $a_i = 9$ với mọi $i$ ($0 \le i \le n$) và $a_n = 9$.

2) Giả sử có chữ số $a_i$ nào đó ($0 \le i \le n - 1$) mà $a_i = a_{i+1}$.
- Nếu $a_i = a_{i+1} = 9$ thì khi thay $a_i$ trong $A$ bởi $a_i - 1 = 8$ được $A_3 = A - 10^i$ chia hết cho $11$, khi thay $a_{i+1}$ trong $A$ bởi $a_{i+1} - 1 = 8$ được $A_4 = A - 10^{i+1}$ chia hết cho $11$, suy ra $A_3 - A_4 = 9\cdot 10^i$ chia hết cho $11$, nhưng điều này không thể xảy ra.
- Nếu $a_i = a_{i+1} = 0$ thì khi thay $a_i$ trong $A$ bởi $a_i + 1 = 1$ được $A_5 = A + 10^i$ chia hết cho $11$, thay $a_{i+1}$ trong $A$ bởi $a_{i+1} + 1 = 1$ được $A_6 = A + 10^{i+1}$ chia hết cho $11$, suy ra $A_6 - A_5 = 9\cdot 10^i$ chia hết cho $11$, nhưng điều này không thể xảy ra.

Do bất kì hai chữ số đứng cạnh nhau phải không bằng nhau nên số phải tìm hoặc có dạng $A = 9090\dots 909$ gồm $2k + 1$ chữ số ($a_{2j} = 9$ và $a_{2j+1} = 0$ với mọi $j$ mà $0 \le j \le k-1$, $a_{2k} = 9$) hoặc có dạng $B = 9090\dots 90$ gồm $2k + 2$ chữ số ($a_{2j} = 0$, và $a_{2j+1} = 9$ với mọi $j$ mà $0 \le j \le k$).

3) Chú ý rằng thay $a_1 = 9$ trong $B$ bởi $8$ được $B - 10 = (A - 1)10$ chia hết cho $11 \Leftrightarrow A - 1$ chia hết cho $11$ mà $A < B$ nên số nhỏ nhất thỏa mãn đề bài có dạng $A = 9090\dots 909$ gồm $k + 1$ chữ số $9$ với điều kiện $A - 1$ chia hết cho $11$. Theo tiêu chuẩn chia hết cho $11$ thì $A - 1$ chia hết cho $11 \Leftrightarrow C$ chia hết cho $11$, trong đó $C$ bằng tổng các chữ số có chỉ số chẵn trừ đi tổng các chữ số có chỉ số lẻ $\Leftrightarrow 9(k + 1) - 1$ chia hết cho $11$.

Số $9(k + 1) - 1$ nhỏ nhất chia hết cho $11$ là $9\cdot 5 - 1 = 44$, lúc đó số $A$ nhỏ nhất phải tìm là $A = 909090909$ có $9$ chữ số. Thử lại đúng. $\square$

*Nhận xét:* 1) Một số bạn dùng tiêu chuẩn chia hết cho 11 để chứng minh các chữ số chỉ số chẵn bằng nhau và chỉ số lẻ bằng nhau. 2) Bằng cách trên có thể giải bài toán tương tự khi thay $11$ bởi một số nguyên tố khác $2, 3, 5$. 3) Khen ngợi các bạn giải tốt ở Vĩnh Phúc, Hà Nội, Nam Định, Thái Bình, Quảng Ninh, Nghệ An, Đắk Lắk, TP. Hồ Chí Minh, Bà Rịa – Vũng Tàu. — *VIỆT HẢI*

## Bài I-2

*Xét tam giác nhọn không cân $ABC$. Gọi $H, I$ và $O$ tương ứng là trực tâm, tâm đường tròn nội tiếp và tâm đường tròn ngoại tiếp tam giác đó. Chứng minh rằng hoặc không có đỉnh nào hoặc có đúng hai đỉnh của tam giác $ABC$ nằm trên đường tròn đi qua $H, I, O$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/imo-i2.svg' | relative_url }}" alt="Hình bài I-2 — Tam giác nhọn ABC với H, I, O">
  <figcaption>Hình bài I-2</figcaption>
</figure>

**Lời giải.** Vì $ABC$ là một tam giác nhọn không cân nên ba điểm $H, I, O$ không thẳng hàng và đều nằm trong đường tròn $(O)$ và vì vậy, cả ba đỉnh của $\triangle ABC$ không thể cùng nằm trên đường tròn $(HIO)$. Bởi lẽ đó, ta chỉ cần chứng minh rằng: *Không thể xảy ra trường hợp chỉ có đúng một đỉnh của tam giác $ABC$ nằm trên đường tròn $(HIO)$.*

Giả sử đỉnh $B$ nằm trên đường tròn $(HIO)$; thế thì ta có: $\widehat{IHO} = \widehat{IBO} = \widehat{IBH} = \widehat{IOH}$ (do $BI$ là phân giác của góc $\widehat{OBH}$; cũng vậy $CI$ và $AI$ tương ứng cũng là phân giác của các góc $\widehat{OCH}$ và $\widehat{OAH}$ theo một tính chất đã biết của tam giác liên quan đến trực tâm và tâm đường tròn ngoại tiếp của tam giác). Và do đó, tam giác $IOH$ cân ở $I$ nên $IH = IO$.

Tiếp theo, ta chứng tỏ rằng: *Nếu góc $\widehat{ACB} \neq 60^\circ$ thì $C$ nằm trên đường tròn $(HIO)$.*

Thật vậy, đặt $IH = IO = d$. Gọi $M$ và $N$ lần lượt là hình chiếu vuông góc của $I$ trên các tia $CO$ và $CH$. Lấy các điểm $O_1$ và $O_2$ trên tia $CO$ sao cho $IO_1 = IO_2 = d$ và $O_1$ nằm trong đoạn $CM$, còn $M$ nằm trong đoạn $O_1 O_2$. Tương tự, lấy các điểm $H_1$ và $H_2$ trên tia $CH$ sao cho $IH_1 = IH_2 = d$ và $H_1$ nằm trong đoạn $CN$, còn $N$ nằm trong đoạn $H_1 H_2$ *(xem hình vẽ)*. Rõ ràng là sẽ xảy ra: $O_1 \equiv O$ hoặc $O_2 \equiv O$; hoặc $H_1 \equiv H$ hoặc $H_2 \equiv H$.

Giả sử $O_1 \equiv O$ và $H_1 \equiv H$ (hoặc $O_2 \equiv O$ và $H_2 \equiv H$); thế thì ta có $CO = CH$ (vì khi đó dễ thấy rằng $\triangle CIO = \triangle CIH$ do $CI$ là phân giác của góc $\widehat{OCH}$ và $IO = IH$). Lại vì $CH = 2OC_0$, trong đó $C_0$ là trung điểm của cạnh $AB$; bởi vậy ta được $CH = 2OC\cos\widehat{ACB}$. Suy ra $\cos\widehat{ACB} = \dfrac{1}{2}$, hay là $\widehat{ACB} = 60^\circ$, trái với giả thiết $\widehat{ACB} \neq 60^\circ$. Mâu thuẫn đó chứng tỏ rằng chỉ có thể xảy ra: hoặc $O_1 \equiv O$ và $H_2 \equiv H$, hoặc $O_2 \equiv O$ và $H_1 \equiv H$. Khi đó ta có $\widehat{IO_1 O_2} = \widehat{IO_2 O_1} = \widehat{IH_1 H_2} = \widehat{IH_2 H_1}$.

Từ đó suy ra $COIH$ là một tứ giác nội tiếp. Nói khác đi là nếu góc $\widehat{ACB} \neq 60^\circ$ mà đường tròn $(HIO)$ đã đi qua đỉnh $B$ thì cũng đi qua đỉnh $C$ và ta thu được kết luận cần tìm.

Bây giờ giả sử cả hai đỉnh $B$ và $C$ đều không nằm trên đường tròn $(HIO)$. Khi đó, theo kết quả vừa chứng minh ở trên thì ta phải có $\widehat{CBA} = 60^\circ$ và $\widehat{ACB} = 60^\circ$, và do đó $\widehat{BAC} = 60^\circ$, dẫn đến trái với giả thiết của bài toán, vì $ABC$ là một tam giác không cân nên cũng không đều. Đến đây, lời giải của bài toán đã được hoàn tất. $\square$

*Nhận xét:* 1) Đường tròn $(HIO)$ đi qua hai trong ba đỉnh của tam giác khi và chỉ khi tam giác $ABC$ có một góc bằng $60^\circ$. 2) Các bạn Mạc Thế Trường, Nguyễn Huy Hoàng (Vĩnh Phúc) và Đặng Tuấn Anh (Nghệ An) có lời giải tốt; bạn Mạc Thế Trường chỉ rõ bài toán này là "Problem 10.2, 2000" trong Cuộc thi giải toán mùa đông Bulgari năm 2000. — *NGUYỄN ĐĂNG PHÁT*

## Bài I-3

*Cho $x, y, z$ là các số thực dương. Chứng minh rằng ta luôn có bất đẳng thức*

$$xyz + 2(x^2 + y^2 + z^2) + 8 \ge 5(x + y + z).$$

*Hỏi đẳng thức xảy ra khi và chỉ khi nào?*

**Lời giải.** Đặt $x = a + 1, y = b + 1, z = c + 1$, với $a > -1, b > -1$ và $c > -1$. Khi đó bất đẳng thức cần chứng minh trở thành

$$(a+1)(b+1)(c+1) + 2\bigl((a+1)^2 + (b+1)^2 + (c+1)^2\bigr) + 8 \ge 5(a + b + c + 3)$$

hay

$$abc + ab + bc + ca + 2(a^2 + b^2 + c^2) \ge 0 \qquad (*).$$

Để ý rằng $(ab)(bc)(ca) = a^2 b^2 c^2 \ge 0$, nên trong ba số $ab, bc, ca$ có ít nhất một số không âm. Không mất tính tổng quát, giả sử rằng $ab \ge 0$. Kết hợp với $c > -1$, ta thấy

$$ab(c + 1) \ge 0 \qquad (1).$$

Mặt khác dễ thấy

$$b^2 + bc + c^2 \ge 0 \qquad (2), \qquad c^2 + ac + a^2 \ge 0 \qquad (3), \qquad a^2 + b^2 \ge 0 \qquad (4).$$

Từ (1), (2), (3), (4) suy ra bất đẳng thức (*) được chứng minh. Do đó bất đẳng thức đã cho được chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 0$, hay $x = y = z = 1$. $\square$

*Nhận xét:* 1) Có nhiều phương án giải: phân tích tổng các đại lượng không âm, dồn biến, hoặc dùng BĐT Schur dạng $4(xy + yz + zx) \le \dfrac{9xyz}{x+y+z} + (x+y+z)^2$. 2) Nhiều bạn ở Hà Nội, Hải Dương, Vĩnh Phúc, Nam Định, Nghệ An, Quảng Trị, Gia Lai, TP. Hồ Chí Minh có lời giải tốt. — *HỒ QUANG VINH*

## Bài I-4

*Cho bảng ô vuông kích thước $5 \times 5$. Hỏi có thể tô màu $16$ ô vuông con của bảng sao cho trong bất kì bảng con $2 \times 2$ nào cũng chỉ có không quá $2$ ô vuông con được tô màu hay không?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/imo-i4.svg' | relative_url }}" alt="Hình bài I-4 — Bảng ô vuông 5×5">
  <figcaption>Hình bài I-4</figcaption>
</figure>

**Lời giải.** Giả sử ta có thể tô màu $16$ ô vuông con của bảng ô vuông kích thước $5 \times 5$ sao cho trong bất kì bảng con $2 \times 2$ nào đều có không quá $2$ ô vuông con được tô màu.

Khi đó, trong bảng con $4 \times 4$ nằm ở góc trên bên trái (bảng có viền đậm) sẽ có tối đa $4 \times 2 = 8$ ô được tô màu (do bảng được hợp thành bởi $4$ bảng $2 \times 2$ độc lập). Suy ra ở $9$ ô không nằm trong bảng $4 \times 4$ vừa nêu phải có tối thiểu $16 - 8 = 8$ ô được tô màu. Vì mỗi bảng $2 \times 2$ đều có không quá $2$ ô vuông được tô màu nên trong $3$ ô đánh dấu $+$ phải có ít nhất $1$ ô không được tô màu. Suy ra trong $9$ ô này phải có đúng $8$ ô được tô màu và trong $3$ ô đánh dấu $+$ phải có $1$ ô không được tô màu. Do đó, mỗi ô đánh dấu $*$ đều nằm trong một bảng $2 \times 2$ mà trong bảng đó đã có $2$ ô được tô màu nên tất cả các ô đánh dấu $*$ đều không được tô màu. Suy ra, trong bảng $3 \times 3$ nằm ở góc trên bên trái phải có $8$ ô được tô màu. Khi đó, tồn tại bảng con $2 \times 2$ (của bảng $3 \times 3$ vừa nêu) có ít nhất $3$ ô được tô màu. Điều này mâu thuẫn với giả thiết trong mỗi bảng $2 \times 2$ chỉ có tối đa $2$ ô được tô màu.

Vì vậy, không thể tô màu $16$ ô vuông con của bảng ô vuông $5 \times 5$ sao cho trong bất kì bảng con $2 \times 2$ nào cũng chỉ có không quá $2$ ô vuông con được tô màu. $\square$

*Nhận xét:* Có 37 bạn tham gia giải đều cho câu trả lời đúng là "Không thể". Một số bạn còn chỉ ra rằng nếu thay "16 ô vuông" bởi "15 ô vuông" thì có thể tô màu được. Khen ngợi các bạn giải gọn gàng ở Nam Định, Phú Thọ, Vĩnh Phúc, Thanh Hóa, Bắc Giang, TP. Hồ Chí Minh, Phú Yên, Gia Lai. — *PHẠM THỊ BẠCH NGỌC*

## Bài I-5

*Trên mặt phẳng, cho một số điểm màu đỏ và một số điểm màu xanh. Người ta nối các điểm khác màu với nhau sao cho hai điều kiện sau được đồng thời thỏa mãn:*
1) *Mỗi điểm màu đỏ được nối với ít nhất một điểm màu xanh;*
2) *Mỗi điểm màu xanh được nối với $1$ hoặc $2$ điểm màu đỏ.*

*Chứng minh rằng có thể xóa đi không quá một nửa số điểm (trong số các điểm đã cho) sao cho với các điểm còn lại, mỗi điểm màu xanh được nối với đúng một điểm màu đỏ.*

**Lời giải** *(Dựa theo lời giải của Vũ Hữu Tiệp, 12 Toán THPT chuyên Thái Bình, Thái Bình).*

Giả sử $m$ và $n$ tương ứng là số điểm màu xanh và số điểm màu đỏ đã cho ($m, n \in \mathbb{N}^*$). Ta gọi một điểm màu xanh là điểm xanh loại 1 nếu nó được nối với đúng $1$ điểm màu đỏ và là điểm xanh loại 2 nếu nó được nối với đúng $2$ điểm màu đỏ.

Giả sử $x$ là số điểm xanh loại 1 và $y$ là số điểm xanh loại 2 ($x, y \in \mathbb{N}, x + y = m$). Đặt $k = \left[\dfrac{n}{2}\right]$.

Ta gọi một phương án xóa các điểm là *phương án tốt* nếu với các điểm còn lại, mỗi điểm màu xanh được nối với đúng một điểm màu đỏ, và trong các điểm bị xóa có đúng $k$ điểm màu đỏ. Xét phương án xóa điểm sau: Xóa $k$ điểm màu đỏ tùy ý và xóa các điểm màu xanh sau đây:
- Tất cả các điểm xanh loại 1 mà mỗi điểm đều được nối với điểm màu đỏ trong số $k$ điểm đã bị xóa;
- Tất cả các điểm xanh loại 2 mà mỗi điểm đều được nối với $2$ điểm màu đỏ trong số $k$ điểm đã bị xóa;
- Tất cả các điểm xanh loại 2 mà mỗi điểm đều không nối với điểm màu đỏ nào trong số $k$ điểm đã bị xóa.

Dễ thấy, phương án xóa điểm nêu trên là một phương án tốt. Ngược lại, dễ thấy, trong mỗi phương án tốt, cùng với $k$ điểm màu đỏ bị xóa ta phải xóa tất cả các điểm màu xanh có tính chất như đã mô tả ở trên.

Từ đó suy ra, có tất cả $C_n^k$ phương án tốt và:
- Mỗi điểm màu xanh loại 1 sẽ bị xóa trong $C_{n-1}^{k-1}$ phương án;
- Mỗi điểm màu xanh loại 2 sẽ bị xóa trong $(C_{n-2}^{k-2} + C_{n-2}^k)$ phương án.

Do đó, tổng số điểm xanh (kể cả lặp) bị xóa trong tất cả $C_n^k$ phương án tốt là:

$$S = x C_{n-1}^{k-1} + y\left(C_{n-2}^{k-2} + C_{n-2}^k\right).$$

Suy ra, theo nguyên lí Dirichlet, phải tồn tại một phương án tốt mà trong đó số điểm xanh bị xóa không vượt quá $t = \dfrac{S}{C_n^k}$.

Để ý rằng $C_{n-1}^{k-1} \le \dfrac{1}{2}C_n^k$ và $C_{n-2}^{k-2} + C_{n-2}^k \le \dfrac{1}{2}C_n^k$, ta có $t \le \dfrac{x + y}{2} = \dfrac{m}{2}$. Kết hợp điều này với $k \le \dfrac{n}{2}$ được $t + k \le \dfrac{m + n}{2}$, nghĩa là phương án tốt này thỏa mãn yêu cầu đề bài. $\square$

*Nhận xét:* Trong số các bạn tham gia giải bài chỉ có bạn Vũ Hữu Tiệp có lời giải đúng. — *NGUYỄN KHẮC MINH*
