---
layout: thtt_article
title: "Một số bài toán ứng dụng của tích ngoài của hai vectơ"
slug: "04-mot-so-bai-toan-ung-dung-cua-tich-ngoai-cua-hai-vecto"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà (GV khối PTCT–Tin, ĐHSP Hà Nội)"
issue: 295
month: "01"
year: 2002
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/295/04-mot-so-bai-toan-ung-dung-cua-tich-ngoai-cua-hai-vecto/
---

Trong THTT số 294 (12/2001) đã giới thiệu về tích ngoài của hai vectơ và một số tính chất của nó. Những tính chất đó sẽ được sử dụng để giải nhiều bài toán hình học dưới đây. Chú ý rằng tích ngoài của hai vectơ cùng phương bằng số $0$.

Bài này xin giới thiệu với bạn đọc những kĩ thuật quan trọng nhất để giải một bài toán bằng tích ngoài. Những kĩ thuật này được thể hiện qua các ví dụ sau.

**Ví dụ 1.** *Cho tứ giác lồi $ABCD$ có $AD$ cắt $BC$ tại $E$. Gọi $I, J$ lần lượt là trung điểm của $AC, BD$. Chứng minh rằng $S(EIJ) = \dfrac{1}{4} S(ABCD)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-04-vd1-tugiac.svg' | relative_url }}" alt="Hình minh họa Ví dụ 1: Tứ giác ABCD và tam giác EIJ">
</figure>

**Giải:** Ta có:
$$\begin{aligned}
S[EIJ] &= \frac{1}{2}\overrightarrow{EI} \wedge \overrightarrow{EJ} = \frac{1}{2}\cdot\frac{1}{2}(\overrightarrow{EA} + \overrightarrow{EC}) \wedge \frac{1}{2}(\overrightarrow{EB} + \overrightarrow{ED}) \\
&= \frac{1}{4}\cdot\frac{1}{2}(\overrightarrow{EA} \wedge \overrightarrow{EB} + \overrightarrow{EC} \wedge \overrightarrow{ED}) \\
&= \frac{1}{4}\cdot\frac{1}{2}(\overrightarrow{EA} \wedge \overrightarrow{EB} + \overrightarrow{EB} \wedge \overrightarrow{EC} + \overrightarrow{EC} \wedge \overrightarrow{ED} + \overrightarrow{ED} \wedge \overrightarrow{EA}) \\
&= \frac{1}{4}\big(S[EAB] + S[EBC] + S[ECD] + S[EDA]\big) = \frac{1}{4} S[ABCD].
\end{aligned}$$
Từ đó suy ra: $S(EIJ) = \dfrac{1}{4} S(ABCD)$.

*Nhận xét:* Lời giải sử dụng tích ngoài không những cho ta biết $S(EIJ) = \dfrac{1}{4} S(ABCD)$ mà còn cho ta biết tam giác $EIJ$ và tứ giác $ABCD$ cùng hướng (một kết quả không dễ chứng minh). Nếu không sử dụng tích ngoài thì phép chứng minh rất dễ phụ thuộc vào hình vẽ do đó phải xét quá nhiều trường hợp.

**Ví dụ 2.** *Cho tam giác $ABC$. Các điểm $A', B', C'$ theo thứ tự thuộc các đường thẳng $BC, CA, AB$. $A'', B'', C''$ theo thứ tự là trung điểm của các đoạn $AA', BB', CC'$. Chứng minh rằng:*
$$S(A''B''C'') = \frac{1}{4} S(A'B'C').$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-04-vd2-tamgiac.svg' | relative_url }}" alt="Hình minh họa Ví dụ 2: Tam giác ABC và tam giác A''B''C''">
</figure>

**Giải:** Ta có:
$$\begin{aligned}
S[A''B''C''] &= \frac{1}{2}\overrightarrow{A''B''} \wedge \overrightarrow{A''C''} = \frac{1}{2}\cdot\frac{1}{2}(\overrightarrow{AB} + \overrightarrow{A'B'}) \wedge \frac{1}{2}(\overrightarrow{AC} + \overrightarrow{A'C'}) \\
&= \frac{1}{4}\left(\frac{1}{2}\overrightarrow{AB} \wedge \overrightarrow{AC} + \frac{1}{2}\overrightarrow{A'B'} \wedge \overrightarrow{AC} + \frac{1}{2}\overrightarrow{AB} \wedge \overrightarrow{A'C'} + \frac{1}{2}\overrightarrow{A'B'} \wedge \overrightarrow{A'C'}\right) \\
&= \frac{1}{4}\left(S[ABC] - \frac{1}{2}\overrightarrow{AC} \wedge \overrightarrow{B'A'} - \frac{1}{2}\overrightarrow{BA} \wedge \overrightarrow{C'A'} + S[A'B'C']\right) \\
&= \frac{1}{4}\big(S[ABC] - S[A'AC] - S[A'BA] + S[A'B'C']\big) = \frac{1}{4} S[A'B'C'].
\end{aligned}$$
Từ đó suy ra: $S(A''B''C'') = \dfrac{1}{4} S(A'B'C')$.

**Ví dụ 3.** *Cho tam giác $ABC$. Qua điểm $M$ bất kì dựng đường thẳng $\Delta$ cắt các đường thẳng $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Chứng minh rằng:*
$$\frac{S[MBC]}{\overline{MA_1}} + \frac{S[MCA]}{\overline{MB_1}} + \frac{S[MAB]}{\overline{MC_1}} = 0.$$

**Giải:** Gọi $\vec{e}$ là véctơ chỉ phương đơn vị của $\Delta$. (Bạn đọc tự vẽ hình.) Ta có:
$$\begin{aligned}
\frac{S[MBC]}{\overline{MA_1}} + \frac{S[MCA]}{\overline{MB_1}} + \frac{S[MAB]}{\overline{MC_1}} &= \frac{\overrightarrow{MA_1} \wedge \overrightarrow{BC}}{2\overline{MA_1}} + \frac{\overrightarrow{MB_1} \wedge \overrightarrow{CA}}{2\overline{MB_1}} + \frac{\overrightarrow{MC_1} \wedge \overrightarrow{AB}}{2\overline{MC_1}} \\
&= \frac{1}{2}\left(\frac{\overrightarrow{MA_1}}{\overline{MA_1}} \wedge \overrightarrow{BC} + \frac{\overrightarrow{MB_1}}{\overline{MB_1}} \wedge \overrightarrow{CA} + \frac{\overrightarrow{MC_1}}{\overline{MC_1}} \wedge \overrightarrow{AB}\right) \\
&= \frac{1}{2}\big(\vec{e} \wedge \overrightarrow{BC} + \vec{e} \wedge \overrightarrow{CA} + \vec{e} \wedge \overrightarrow{AB}\big) \\
&= \frac{1}{2}\vec{e} \wedge \big(\overrightarrow{BC} + \overrightarrow{CA} + \overrightarrow{AB}\big) = \frac{1}{2}\vec{e} \wedge \vec{0} = 0 \quad (\text{đpcm}).
\end{aligned}$$

**Ví dụ 4.** *Cho lục giác lồi $ABCDEF$. Gọi $M, N, P, Q, R, S$ theo thứ tự là trung điểm của các cạnh $AB, DE, CD, FA, EF, BC$. Chứng minh rằng: $MN, PQ, RS$ đồng qui khi và chỉ khi $S(AEC) = S(BFD)$.*

**Giải:** Bạn đọc tự vẽ hình. Lấy điểm $O$ bất kì, ta thấy:
$$\begin{aligned}
4\big(\overrightarrow{OM} \wedge \overrightarrow{ON} + \overrightarrow{OP} \wedge \overrightarrow{OQ} + \overrightarrow{OR} \wedge \overrightarrow{OS}\big)
&= (\overrightarrow{OA} + \overrightarrow{OB}) \wedge (\overrightarrow{OD} + \overrightarrow{OE}) + (\overrightarrow{OC} + \overrightarrow{OD}) \wedge (\overrightarrow{OF} + \overrightarrow{OA}) + (\overrightarrow{OE} + \overrightarrow{OF}) \wedge (\overrightarrow{OB} + \overrightarrow{OC}) \\
&= \overrightarrow{OA} \wedge \overrightarrow{OD} + \overrightarrow{OA} \wedge \overrightarrow{OE} + \overrightarrow{OB} \wedge \overrightarrow{OD} + \overrightarrow{OB} \wedge \overrightarrow{OE} \\
&\quad + \overrightarrow{OC} \wedge \overrightarrow{OF} + \overrightarrow{OC} \wedge \overrightarrow{OA} + \overrightarrow{OD} \wedge \overrightarrow{OF} + \overrightarrow{OD} \wedge \overrightarrow{OA} \\
&\quad + \overrightarrow{OE} \wedge \overrightarrow{OB} + \overrightarrow{OE} \wedge \overrightarrow{OC} + \overrightarrow{OF} \wedge \overrightarrow{OB} + \overrightarrow{OF} \wedge \overrightarrow{OC} \\
&= (\overrightarrow{OA} \wedge \overrightarrow{OE} + \overrightarrow{OE} \wedge \overrightarrow{OC} + \overrightarrow{OC} \wedge \overrightarrow{OA}) - (\overrightarrow{OB} \wedge \overrightarrow{OF} + \overrightarrow{OF} \wedge \overrightarrow{OD} + \overrightarrow{OD} \wedge \overrightarrow{OB}) \\
&= 2\big(S[OAE] + S[OEC] + S[OCA]\big) - 2\big(S[OBF] + S[OFD] + S[ODB]\big) \\
&= 2\big(S[AEC] - S[BFD]\big).
\end{aligned}$$
Suy ra:
$$(\overrightarrow{OM} \wedge \overrightarrow{ON}) + (\overrightarrow{OP} \wedge \overrightarrow{OQ}) + (\overrightarrow{OR} \wedge \overrightarrow{OS}) = S[AEC] - S[BFD]. \qquad (*)$$
Nhờ $(*)$ bài toán được giải quyết đơn giản như sau: Đặt $O = MN \cap PQ$. Ta thấy:
$$\overrightarrow{OM} \wedge \overrightarrow{ON} = \overrightarrow{OP} \wedge \overrightarrow{OQ} = 0.$$
Vậy:
$$\begin{aligned}
MN, PQ, RS \text{ đồng qui} &\iff \overrightarrow{OR} \wedge \overrightarrow{OS} = 0 \\
&\iff \overrightarrow{OM} \wedge \overrightarrow{ON} + \overrightarrow{OP} \wedge \overrightarrow{OQ} + \overrightarrow{OR} \wedge \overrightarrow{OS} = 0 \\
&\iff S[ACE] - S[BFD] = 0 \\
&\iff S(ACE) - S(BFD) = 0 \quad (\text{vì các tam giác } ACE, BFD \text{ cùng hướng}) \\
&\iff S(ACE) = S(BFD).
\end{aligned}$$

**Ví dụ 5.** *Cho tam giác $ABC$ và điểm $M$ khác $A, B, C$. Các đường thẳng qua $M$, lần lượt vuông góc với $MA, MB, MC$, cắt các đường thẳng $BC, CA, AB$ tại $A_1, B_1, C_1$. Chứng minh rằng $A_1, B_1, C_1$ thẳng hàng.*

**Giải:** Bạn đọc tự vẽ hình. Ta có:
$$\frac{\overline{A_1 B}}{\overline{A_1 C}} = \frac{S[MA_1 B]}{S[MA_1 C]} = \frac{\overrightarrow{MA_1} \wedge \overrightarrow{MB}}{\overrightarrow{MA_1} \wedge \overrightarrow{MC}} = \frac{MB \cdot \sin(\overrightarrow{MA_1}, \overrightarrow{MB})}{MC \cdot \sin(\overrightarrow{MA_1}, \overrightarrow{MC})}. \qquad (1)$$
Mặt khác:
$$\begin{cases}
(\overrightarrow{MA_1}, \overrightarrow{MB}) \equiv (\overrightarrow{MA_1}, \overrightarrow{MA}) + (\overrightarrow{MA}, \overrightarrow{MB}) \pmod{360^\circ} \\
(\overrightarrow{MA_1}, \overrightarrow{MC}) \equiv (\overrightarrow{MA_1}, \overrightarrow{MA}) + (\overrightarrow{MA}, \overrightarrow{MC}) \pmod{360^\circ}.
\end{cases}$$
Có thể xảy ra một trong hai trường hợp góc $(\overrightarrow{MA_1}, \overrightarrow{MA}) \equiv 90^\circ \pmod{360^\circ}$ hoặc $(\overrightarrow{MA_1}, \overrightarrow{MA}) \equiv -90^\circ \pmod{360^\circ}$. Tuy nhiên, trong cả hai trường hợp ta đều có:
$$\frac{\sin(\overrightarrow{MA_1}, \overrightarrow{MB})}{\sin(\overrightarrow{MA_1}, \overrightarrow{MC})} = \frac{\cos(\overrightarrow{MA}, \overrightarrow{MB})}{\cos(\overrightarrow{MA}, \overrightarrow{MC})}. \qquad (2)$$
Từ (1) và (2) suy ra:
$$\frac{\overline{A_1 B}}{\overline{A_1 C}} = \frac{MB \cdot \cos(\overrightarrow{MA}, \overrightarrow{MB})}{MC \cdot \cos(\overrightarrow{MA}, \overrightarrow{MC})}. \qquad (3)$$
Tương tự như vậy:
$$\frac{\overline{B_1 C}}{\overline{B_1 A}} = \frac{MC \cdot \cos(\overrightarrow{MB}, \overrightarrow{MC})}{MA \cdot \cos(\overrightarrow{MB}, \overrightarrow{MA})}, \qquad (4)$$
$$\frac{\overline{C_1 A}}{\overline{C_1 B}} = \frac{MA \cdot \cos(\overrightarrow{MC}, \overrightarrow{MA})}{MB \cdot \cos(\overrightarrow{MC}, \overrightarrow{MB})}. \qquad (5)$$
Nhân theo từng vế các đẳng thức (3), (4), (5), theo định lí Mênêlauýt thì ba điểm $A_1, B_1, C_1$ thẳng hàng.

**Ví dụ 6.** *Cho tam giác $ABC$. Giả sử $M, N, P$ theo thứ tự thuộc các đường thẳng $BC, CA, AB$, chứng minh rằng: $AM, BN, CP$ đồng quy hoặc đôi một song song khi và chỉ khi:*
$$\frac{\sin(\overrightarrow{AM}, \overrightarrow{AB})}{\sin(\overrightarrow{AM}, \overrightarrow{AC})} \cdot \frac{\sin(\overrightarrow{BN}, \overrightarrow{BC})}{\sin(\overrightarrow{BN}, \overrightarrow{BA})} \cdot \frac{\sin(\overrightarrow{CP}, \overrightarrow{CA})}{\sin(\overrightarrow{CP}, \overrightarrow{CB})} = -1.$$

**Giải:** Theo định lí Xêva ta thấy: $AM, BN, CP$ đồng quy hoặc đôi một song song
$$\begin{aligned}
&\iff \frac{\overline{MB}}{\overline{MC}} \cdot \frac{\overline{NC}}{\overline{NA}} \cdot \frac{\overline{PA}}{\overline{PB}} = -1 \\
&\iff \frac{S[MBA]}{S[MCA]} \cdot \frac{S[NCB]}{S[NAB]} \cdot \frac{S[PAC]}{S[PBC]} = -1 \\
&\iff \frac{S[AMB]}{S[AMC]} \cdot \frac{S[BNC]}{S[BNA]} \cdot \frac{S[CPA]}{S[CPB]} = -1 \\
&\iff \frac{\overrightarrow{AM} \wedge \overrightarrow{AB}}{\overrightarrow{AM} \wedge \overrightarrow{AC}} \cdot \frac{\overrightarrow{BN} \wedge \overrightarrow{BC}}{\overrightarrow{BN} \wedge \overrightarrow{BA}} \cdot \frac{\overrightarrow{CP} \wedge \overrightarrow{CA}}{\overrightarrow{CP} \wedge \overrightarrow{CB}} = -1 \\
&\iff \frac{AM \cdot AB \cdot \sin(\overrightarrow{AM}, \overrightarrow{AB})}{AM \cdot AC \cdot \sin(\overrightarrow{AM}, \overrightarrow{AC})} \cdot \frac{BN \cdot BC \cdot \sin(\overrightarrow{BN}, \overrightarrow{BC})}{BN \cdot BA \cdot \sin(\overrightarrow{BN}, \overrightarrow{BA})} \cdot \frac{CP \cdot CA \cdot \sin(\overrightarrow{CP}, \overrightarrow{CA})}{CP \cdot CB \cdot \sin(\overrightarrow{CP}, \overrightarrow{CB})} = -1.
\end{aligned}$$
Điều này tương đương với đẳng thức phải chứng minh.

*Nhận xét:* Kết quả trên rất có lợi trong việc chứng minh sự đồng quy của ba đường thẳng. Nó được gọi là định lí Xêva dạng sin và được chứng minh một cách chặt chẽ như trên.

**Ví dụ 7.** *Cho tam giác $ABC$. Với mỗi điểm $M$ chứng minh rằng:*
$$S[MBC]\overrightarrow{MA} + S[MCA]\overrightarrow{MB} + S[MAB]\overrightarrow{MC} = \vec{0}.$$

**Giải:** Đặt $\vec{u} = S[MBC]\overrightarrow{MA} + S[MCA]\overrightarrow{MB} + S[MAB]\overrightarrow{MC}$. Ta thấy:
$$\begin{aligned}
\vec{u} \wedge \overrightarrow{MA} &= S[MCA](\overrightarrow{MB} \wedge \overrightarrow{MA}) + S[MAB](\overrightarrow{MC} \wedge \overrightarrow{MA}) \\
&= 2\big(S[MCA] \cdot S[MBA] + S[MAB] \cdot S[MCA]\big) \\
&= 2\big(S[MCA] \cdot S[MBA] - S[MBA] \cdot S[MCA]\big) = 0.
\end{aligned}$$
Tương tự như vậy: $\vec{u} \wedge \overrightarrow{MB} = 0$, $\vec{u} \wedge \overrightarrow{MC} = 0$.

Suy ra: $\vec{u}$ cùng phương với các véctơ $\overrightarrow{MA}, \overrightarrow{MB}, \overrightarrow{MC}$.

Chú ý rằng, trong ba véctơ $\overrightarrow{MA}, \overrightarrow{MB}, \overrightarrow{MC}$ ta luôn chọn được hai véctơ không cùng phương. Vậy $\vec{u} = \vec{0}$ (đpcm).

*Nhận xét:* Kết quả trên đôi khi được phát biểu dưới dạng khác:

Cho ba véctơ $\vec{a}, \vec{b}, \vec{c}$. Chứng minh rằng:
$$(\vec{b} \wedge \vec{c})\vec{a} + (\vec{c} \wedge \vec{a})\vec{b} + (\vec{a} \wedge \vec{b})\vec{c} = \vec{0}.$$
