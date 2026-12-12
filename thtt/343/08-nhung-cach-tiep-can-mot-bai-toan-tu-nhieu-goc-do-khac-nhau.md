---
layout: thtt_article
title: "Những cách tiếp cận một bài toán từ nhiều góc độ khác nhau"
slug: "08-nhung-cach-tiep-can-mot-bai-toan-tu-nhieu-goc-do-khac-nhau"
section: "Tìm tòi & Sáng tạo"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 343
month: "01"
year: 2006
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/343/08-nhung-cach-tiep-can-mot-bai-toan-tu-nhieu-goc-do-khac-nhau/
---

Trong kì thi chọn học sinh giỏi Quốc gia THPT môn Toán, Bảng A năm học 2004–2005 có một bài toán hình học phẳng (bài 2) mà đề và đáp án đã được giới thiệu trên tạp chí THTT số 340, tháng 10/2005. Bài viết này giới thiệu với bạn đọc những cách tiếp cận và khai thác bài toán đó dưới những góc độ khác nhau. Để bạn đọc dễ theo dõi, trước hết xin nhắc lại nội dung đề toán.

**Bài 2.** *Trong mặt phẳng cho đường tròn $(O)$ tâm $O$ bán kính $R$ và hai điểm $A, B$ cố định trên đường tròn đó sao cho chúng không thẳng hàng với $O$. Xét một điểm $C$ trên $(O)$, $C$ không trùng với $A$ và $B$. Dựng các đường tròn sau: $(O_1)$ đi qua $A$ và tiếp xúc với $BC$ tại $C$, và $(O_2)$ đi qua $B$, tiếp xúc với $AC$ tại $C$. Hai đường tròn $(O_1)$ và $(O_2)$ cắt lại nhau ở điểm $D$ khác $C$. Chứng minh rằng:*
1) $CD \le R$;
2) *Đường thẳng $CD$ luôn đi qua một điểm cố định khi $C$ di động trên $(O)$ và $C$ không trùng với $A$ và $B$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/goc-do-hinh-1.svg' | relative_url }}" alt="Hình vẽ minh họa bài toán hình học VMO 2005">
  <figcaption>Hình minh họa bài toán với các đường tròn $(O)$, $(O_1)$, $(O_2)$ và điểm cố định $P$</figcaption>
</figure>

**Lời giải 1.** Đó chính là đáp án của bài toán trên THTT số 340. Đáp án này là một phương án giải của bài toán, trong đó sử dụng đến định lí sin, định lí côsin và công thức biến đổi lượng giác.

Lời giải này không đòi hỏi vẽ thêm hình phụ mà vẫn lập luận chặt chẽ khi xét đầy đủ hai trường hợp về góc $\widehat{ACB}$ có thể nhọn hay tù, tuy việc đòi hỏi cần thiết phải huy động đến các định lí sin và côsin không được tự nhiên cho lắm. Vì vậy, chúng ta có cơ sở để tin chắc rằng có nhiều cách nhìn (tiếp cận) bài toán từ những góc độ khác nhau sao cho lời giải đưa ra được tự nhiên hơn.

**Lời giải 2.**

1) Theo giả thiết thì các cặp đoạn thẳng $O_1C, OO_2$ và $O_2C, OO_1$ theo thứ tự vuông góc với $BC$ và $CA$. Từ đó suy ra $OO_1CO_2$ là một hình bình hành, vì vậy trung điểm $I$ của $OC$ cũng là trung điểm của $O_1O_2$. Mặt khác, $O_1O_2$ là đường trung trực của $CD$, cắt $CD$ tại trung điểm $J$ của nó. Từ đó suy ra $IJ \parallel OD$ và tam giác $OCD$ là vuông ở $D$. Bởi vậy ta có $CD \le OC = R$, đpcm. Ngoài ra, dễ thấy rằng: $CD_{\max} = R \Leftrightarrow D \equiv O \Leftrightarrow OC \perp AB$.

2) Vì $B$ không đối xứng với $A$ qua $O$ nên dây $AB$ chia đường tròn $(O)$ thành hai cung: cung lớn $\widehat{A\gamma B}$ chứa góc nhọn $\gamma$ và cung nhỏ $\widehat{A\gamma' B}$ chứa góc tù $\gamma' = 180^\circ - \gamma$. Ta xét hai trường hợp:

- Nếu $C \in \widehat{A\gamma B}$ thì $\widehat{ACB} = \gamma < 90^\circ$; khi đó $O$ và $D$ nằm cùng phía với $C$ đối với $AB$. Gọi $C'$ là giao điểm thứ hai của tia $CD$ và $(O)$, thế thì $D$ thuộc đoạn $CC'$ và tia $DC'$ nằm trong góc (giữa hai tia) $\widehat{ADB}$. Góc $\widehat{CDA}$ là góc nội tiếp của đường tròn $(O_1)$ chắn cung bù của cung $\widehat{ADC}$ nên $\widehat{CDA} = 180^\circ - \dfrac{1}{2}\text{sđ}\widehat{ADC}$. Bởi vậy góc $\widehat{ADC'}$ kề bù của $\widehat{CDA}$ có số đo $\widehat{ADC'} = \dfrac{1}{2}\text{sđ}\widehat{ADC}$ và do đó $\widehat{ADC'} = \widehat{ACB}$, trong đó góc (giữa hai tia) $\widehat{ACB}$ là góc *nội tiếp* của đường tròn $(O_1)$ có một cạnh chứa dây $CA$ của $(O_1)$ và cạnh kia là tia tiếp tuyến $CB$ tại $C$ của $(O_1)$.

*(Chính vì lẽ đó mà ta cũng xem và gọi góc (giữa hai tia) $\widehat{ADC'}$, kề bù của $\widehat{CDA}$ có một cạnh chứa dây $DA$ và cạnh kia $DC'$ mà tia đối của nó chứa dây $DC$ của $(O_1)$ là góc nội tiếp suy rộng chắn cung $\widehat{ADC}$ của đường tròn $(O_1)$ ngoại tiếp $\triangle CDA$).* Với cách quan niệm đó và lập luận tương tự, ta được: $\widehat{C'DB} = \widehat{ACB}$ (hai góc *nội tiếp* của $(O_2)$ cùng chắn cung $\widehat{CDB}$). Từ đó $\widehat{ADB} = \widehat{AOB}$ và $D$ thuộc cung $\widehat{AOB}$ chứa góc $\widehat{AOB} = 2\gamma$ của đường tròn $(AOB)$, đồng thời đường thẳng $DC'$ cũng tức là *đường thẳng $CD$ đi qua một điểm cố định là trung điểm $P$ của cung bù của cung $\widehat{AOB}$ thuộc đường tròn $(AOB)$.*

- Nếu $C \in \widehat{A\gamma' B}$ thì $\widehat{ACB} = \gamma' = 180^\circ - \gamma > 90^\circ$; khi đó $D$ nằm khác phía với $C$ đối với $(AB)$ và do đó, $D$ vẫn nằm cùng phía với $O$ đối với $(AB)$. Trong trường hợp này đối với $(O_1)$ và $(O_2)$ theo thứ tự ta có: $\widehat{ADC} = \widehat{ACB'}$ và $\widehat{CDB} = \widehat{A'CB}$ (bạn đọc tự vẽ hình), trong đó $CB'$ là tia đối của tia $CB$; $CA'$ là tia đối của tia $CA$. Mặt khác $\widehat{ACB'} = \widehat{A'CB} = 180^\circ - \widehat{ACB} = \gamma$. Từ đó $\widehat{ADC} = \widehat{CDB} = \dfrac{1}{2}\widehat{ADB} = \dfrac{1}{2}\widehat{AOB}$ và các kết luận rút ra trong trường hợp góc $\widehat{ACB}$ nhọn đã xét ở trên vẫn còn nguyên hiệu lực.

Sau đây các phương án giải tiếp theo (chỉ đề cập lời giải phần 2) của bài toán.

**Lời giải 3.** Rõ ràng lời giải 2 trên đây chỉ đòi hỏi vốn kiến thức hình học môn Toán bậc THCS, nhưng nhất thiết lập luận phải chặt chẽ, xét đầy đủ hai trường hợp về góc $\widehat{ACB}$. Tuy nhiên, nếu sử dụng *góc định hướng giữa hai đường thẳng* $[\bmod \pi]$ và *giữa hai vectơ* $[\bmod 2\pi]$ thì lời giải sẽ ngắn gọn hơn; ngoài ra, còn dễ dàng chỉ ra được quỹ tích của điểm $D$. Thật vậy, ta có:

$$(DA, DC) = (AD, AC) + (CA, CD) = (CA, CD) + (CD, CB) = (CA, CB) \pmod{\pi}.$$

Tương tự

$$(DC, DB) = (CD, CB) + (BC, BD) = (CA, CD) + (CD, CB) = (CA, CB) \pmod{\pi}.$$

Từ đó suy ra:

$$(DA, DB) = 2(DA, DC) = 2(DC, DB) = 2(CA, CB) = (\overrightarrow{OA}, \overrightarrow{OB}) \pmod{2\pi}.$$

Đẳng thức $(DA, DB) = (\overrightarrow{OA}, \overrightarrow{OB}) \pmod{2\pi}$ nói lên rằng: $(\overrightarrow{DA}, \overrightarrow{DB}) = (\overrightarrow{OA}, \overrightarrow{OB}) \pmod{2\pi}$.

Sau đó, ta dễ dàng kết luận được rằng: Nếu $\{C\}$ là $(O) \setminus \{A, B\}$ thì $\{D\}$ là $\widehat{AOB} \setminus \{A, B\}$ ($\{C\}$ – kí hiệu tập hợp các điểm $C$). Có thể chứng minh điều đó bằng cách chỉ ra rằng nếu một đường thẳng (tia) bất kì đi qua $P$, cắt $(O)$ ở hai điểm $C_1, C_2$ và cắt cung $\widehat{AOB}$ ở điểm $D$ thì hai cặp đường tròn $(O_1), (O_2)$ và $(O_1'), (O_2')$ ứng với hai điểm $C_1, C_2$ đều nhận $D$ là giao điểm thứ hai, khác $C$ của chúng. Ngoài ra, cũng từ các đẳng thức thu được về góc định hướng, kết luận nêu ra ở lời giải 2 vẫn còn nguyên hiệu lực.

**Lời giải 4.** Vì $C$ di động trên $(O)$ nhưng $C \notin \{A, B\}$ nên ta lại đặc biệt chú ý đến $A$ và $B$, hai vị trí bị loại trừ của điểm $C$. Quan sát khi $C \to A$ (hoặc $C \to B$) ta nhận ra rằng đến khi $C \equiv A$ thì $(O_1)$ trở thành "đường tròn điểm $A$", $(CA)$ trở thành tiếp tuyến $(AA)$ tại $A$ của $(O)$ và $(O_2)$ trùng $(O)$, $D \equiv C \equiv A$ và do đó $(CD)$ cũng chính là $(AA)$. Cũng vậy, cho $C \to B$ đến khi $C \equiv B$ thì $D \equiv C \equiv B$ và khi đó $(CD)$ chính là tiếp tuyến $(BB)$ tại $B$ của $(O)$. Điều đó khiến ta *dự đoán* $(CD)$ đi qua $P = (AA) \cap (BB)$. Gọi $E$ và $F$ theo thứ tự là giao điểm thứ hai của $(PA)$ với $(O_1)$ và của $(PB)$ với $(O_2)$. Thế thì: $\widehat{AEC} = \widehat{ACB} = \gamma = \widehat{CFB}$ rồi đặt $\widehat{BAC} = \alpha$ và $\widehat{CBA} = \beta$ thì $\widehat{ECA} = \alpha$ và $\widehat{BCF} = \beta$ (do $\widehat{PAB} = \widehat{ABP} = \gamma$). Từ đó $E, C, F$ thẳng hàng, $EF \parallel AB$, do đó $AE = BF$. Từ đây suy ra điểm $P$ có cùng phương tích với $(O_1)$ và $(O_2)$; bởi vậy $P$ phải thuộc đường thẳng $CD$.

**Lời giải 5.** Vì ba đường thẳng $AP, BP$ và $CD$ đều xuất phát từ các đỉnh của tam giác $ABC$ nên việc chứng minh $(CD)$ đi qua $P$ có thể hi vọng nhờ vào điều kiện đủ của định lí Céva. Bạn đọc có thể tự kiểm nghiệm điều này trên cơ sở định lí Céva dưới dạng lượng giác.

*Cuối cùng,* điểm $C$ di động trên $(O)$ kéo theo tâm $O_i$ của $(O_i)$ ($i = 1, 2$) cũng chuyển động theo.

Trong khi $\{D\}$ là một cung tròn $\widehat{AOB} \setminus \{A, B\}$ thì $\{O_i\}$ ($i = 1, 2$) lại là đường tròn loại bỏ đi hai điểm. Đề nghị bạn đọc chỉ rõ hai đường tròn quỹ tích đó của $O_1$ và $O_2$.
